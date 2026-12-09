import os
import glob
import time
import shutil
import tempfile
import unicodedata
from datetime import datetime, timezone
import pandas as pd
import requests
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.dialects.postgresql import insert as pg_insert

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
load_dotenv(os.path.join(ROOT_DIR, ".env"))

PASTA_CENSO = os.getenv("CENSO_PASTA_ORIGEM", r"E:\Progress10\TEMP").strip()
# Travado exclusivamente no CENSO_FUNFARME para nunca abrir CENSO_COMPLETO
PADRAO_ARQUIVO = os.getenv("CENSO_PADRAO_ARQUIVO", "CENSO_FUNFARME*.xls*").strip()
API_URL_CENSO = os.getenv("CENSO_API_URL", "").strip()
API_KEY_CENSO = os.getenv("CENSO_SYNC_KEY", "").strip().strip("'\"")
INTERVALO_MINUTOS = int(os.getenv("CENSO_INTERVALO_MINUTOS", "30"))


def _normalizar_texto_censo(texto: str) -> str:
    nfd = unicodedata.normalize("NFD", str(texto or "").replace("\xa0", " ").strip())
    return "".join(c for c in nfd if unicodedata.category(c) != "Mn").upper()


def localizar_planilha_censo_funfarme(pasta: str, padrao: str) -> str:
    if not os.path.isdir(pasta):
        raise FileNotFoundError(f"Diretório não encontrado: {pasta}")

    # Prioriza exatamente CENSO_FUNFARME.XLSX / CENSO_FUNFARME.xlsx
    for nome_exato in ("CENSO_FUNFARME.XLSX", "CENSO_FUNFARME.xlsx", "CENSO_FUNFARME.xls"):
        caminho_exato = os.path.join(pasta, nome_exato)
        if os.path.isfile(caminho_exato):
            return caminho_exato

    # Fallback apenas para arquivos que comecem com CENSO_FUNFARME (nunca CENSO_COMPLETO)
    candidatos = [
        arq for arq in glob.glob(os.path.join(pasta, padrao))
        if not os.path.basename(arq).startswith("~$")
        and "COMPLETO" not in os.path.basename(arq).upper()
    ]

    if not candidatos:
        raise FileNotFoundError(f"Planilha CENSO_FUNFARME não encontrada em {pasta}")

    return max(candidatos, key=os.path.getmtime)


def processar_planilha_censo(caminho_original: str) -> tuple[str, list[dict]]:
    """
    Copia CENSO_FUNFARME.XLSX para temp, localiza o cabeçalho ('Unidade de internação')
    e consolida por unidade:
    - qtd_internacao (total de pacientes internados na unidade)
    - qtd_altas (coluna 'Alta Médica' preenchida)
    - qtd_leitos_cedidos e qtd_leitos_regulados (coluna 'Regulação NIR')
    """
    nome_arquivo = os.path.basename(caminho_original)
    fd, caminho_temp = tempfile.mkstemp(suffix=os.path.splitext(nome_arquivo)[1])
    os.close(fd)

    try:
        shutil.copy2(caminho_original, caminho_temp)
        df_bruto = pd.read_excel(caminho_temp, sheet_name=0, header=None)
    finally:
        if os.path.exists(caminho_temp):
            os.remove(caminho_temp)

    linha_cabecalho = None
    for idx in range(min(25, len(df_bruto))):
        valores_linha = [
            _normalizar_texto_censo(v).lower()
            for v in df_bruto.iloc[idx].tolist()
            if pd.notna(v)
        ]
        if any("unidade de intern" in val or val == "unidade" for val in valores_linha):
            linha_cabecalho = idx
            break

    if linha_cabecalho is None:
        raise ValueError(f"Coluna 'Unidade de internação' não encontrada em '{nome_arquivo}'.")

    colunas = [
        str(c).replace("\xa0", " ").strip() if pd.notna(c) else f"col_{i}"
        for i, c in enumerate(df_bruto.iloc[linha_cabecalho].tolist())
    ]
    df = df_bruto.iloc[linha_cabecalho + 1 :].copy()
    df.columns = colunas

    col_unidade = None
    col_alta = None
    col_nir = None

    for c in df.columns:
        c_norm = _normalizar_texto_censo(c)
        if not col_unidade and ("UNIDADE DE INTERN" in c_norm or c_norm == "UNIDADE"):
            col_unidade = c
        elif not col_alta and ("ALTA MEDICA" in c_norm or c_norm == "ALTA"):
            col_alta = c
        elif not col_nir and ("REGULACAO NIR" in c_norm or "REGULACAO" in c_norm or c_norm == "NIR"):
            col_nir = c

    if not col_unidade:
        raise ValueError(f"Coluna 'Unidade de internação' não identificada em '{nome_arquivo}'.")

    agrupado: dict[str, dict] = {}

    for _, row in df.iterrows():
        raw_un = row.get(col_unidade)
        if pd.isna(raw_un):
            continue
        unidade_str = str(raw_un).replace("\xa0", " ").strip()
        unidade_lower = unidade_str.lower()
        if (
            not unidade_str
            or unidade_lower == "unidade de internação"
            or unidade_lower == "unidade de internacao"
            or unidade_lower.startswith("total")
        ):
            continue

        item = agrupado.setdefault(
            unidade_str,
            {
                "nome_unidade": unidade_str,
                "qtd_internacao": 0,
                "qtd_altas": 0,
                "qtd_leitos_cedidos": 0,
                "qtd_leitos_regulados": 0,
            },
        )
        item["qtd_internacao"] += 1

        # Coluna Alta Médica
        if col_alta is not None:
            raw_alta = row.get(col_alta)
            if pd.notna(raw_alta):
                alta_norm = _normalizar_texto_censo(raw_alta)
                if alta_norm not in ("", "NAN", "NONE", "NULL", "NAO", "N", "-", "0"):
                    item["qtd_altas"] += 1

        # Coluna Regulação NIR (Leitos Cedidos / Leitos Regulados)
        if col_nir is not None:
            raw_nir = row.get(col_nir)
            if pd.notna(raw_nir):
                nir_norm = _normalizar_texto_censo(raw_nir)
                if "CEDID" in nir_norm:
                    item["qtd_leitos_cedidos"] += 1
                if "REGULAD" in nir_norm:
                    item["qtd_leitos_regulados"] += 1

    registros = [agrupado[k] for k in sorted(agrupado.keys())]
    return nome_arquivo, registros


def persistir_censo_no_banco(db, itens: list[dict]) -> dict:
    """Garante a existência da tabela e grava nome_unidade, qtd_internacao, altas e NIR no PostgreSQL."""
    from app.models.models import Base, CensoInternacaoUnidade

    # Garante que censo_internacao_unidades (e programacoes_assistenciais) existam no banco
    bind_engine = db.get_bind()
    if bind_engine is not None:
        Base.metadata.create_all(bind=bind_engine)

    db.execute(text("""
        ALTER TABLE censo_internacao_unidades
        ADD COLUMN IF NOT EXISTS qtd_altas INTEGER NOT NULL DEFAULT 0
    """))
    db.execute(text("""
        ALTER TABLE censo_internacao_unidades
        ADD COLUMN IF NOT EXISTS qtd_leitos_cedidos INTEGER NOT NULL DEFAULT 0
    """))
    db.execute(text("""
        ALTER TABLE censo_internacao_unidades
        ADD COLUMN IF NOT EXISTS qtd_leitos_regulados INTEGER NOT NULL DEFAULT 0
    """))

    agora_utc = datetime.now(timezone.utc)
    mapa_unidades: dict[str, dict] = {}
    for item in itens:
        nome = str(item.get("nome_unidade") or "").replace("\xa0", " ").strip()
        if not nome:
            continue
        atual = mapa_unidades.setdefault(
            nome,
            {
                "qtd_internacao": 0,
                "qtd_altas": 0,
                "qtd_leitos_cedidos": 0,
                "qtd_leitos_regulados": 0,
            },
        )
        atual["qtd_internacao"] += int(item.get("qtd_internacao") or 0)
        atual["qtd_altas"] += int(item.get("qtd_altas") or 0)
        atual["qtd_leitos_cedidos"] += int(item.get("qtd_leitos_cedidos") or 0)
        atual["qtd_leitos_regulados"] += int(item.get("qtd_leitos_regulados") or 0)

    nomes_atuais = set(mapa_unidades.keys())

    if nomes_atuais:
        db.query(CensoInternacaoUnidade).filter(
            CensoInternacaoUnidade.nome_unidade.notin_(list(nomes_atuais))
        ).update(
            {
                "qtd_internacao": 0,
                "qtd_altas": 0,
                "qtd_leitos_cedidos": 0,
                "qtd_leitos_regulados": 0,
                "atualizado_em": agora_utc,
            },
            synchronize_session=False,
        )

    if mapa_unidades:
        valores_upsert = [
            {
                "nome_unidade": nome,
                "qtd_internacao": dados["qtd_internacao"],
                "qtd_altas": dados["qtd_altas"],
                "qtd_leitos_cedidos": dados["qtd_leitos_cedidos"],
                "qtd_leitos_regulados": dados["qtd_leitos_regulados"],
                "atualizado_em": agora_utc,
            }
            for nome, dados in mapa_unidades.items()
        ]
        stmt = pg_insert(CensoInternacaoUnidade.__table__).values(valores_upsert)
        stmt = stmt.on_conflict_do_update(
            index_elements=["nome_unidade"],
            set_={
                "qtd_internacao": stmt.excluded.qtd_internacao,
                "qtd_altas": stmt.excluded.qtd_altas,
                "qtd_leitos_cedidos": stmt.excluded.qtd_leitos_cedidos,
                "qtd_leitos_regulados": stmt.excluded.qtd_leitos_regulados,
                "atualizado_em": stmt.excluded.atualizado_em,
            },
        )
        db.execute(stmt)

    db.commit()
    return {
        "sucesso": True,
        "unidades_atualizadas": len(mapa_unidades),
        "total_internados": sum(d["qtd_internacao"] for d in mapa_unidades.values()),
    }


def executar_sincronizacao_censo() -> dict:
    caminho = localizar_planilha_censo_funfarme(PASTA_CENSO, PADRAO_ARQUIVO)
    nome_arq, resumo_unidades = processar_planilha_censo(caminho)
    total_pacientes = sum(u["qtd_internacao"] for u in resumo_unidades)
    print(f"📄 [CENSO] Lido '{nome_arq}' -> {total_pacientes} internados em {len(resumo_unidades)} unidades.")

    if API_URL_CENSO and "127.0.0.1" not in API_URL_CENSO and "localhost" not in API_URL_CENSO:
        headers = {"Content-Type": "application/json"}
        if API_KEY_CENSO:
            headers["X-API-KEY"] = API_KEY_CENSO
        resp = requests.post(
            API_URL_CENSO,
            json={"arquivo": nome_arq, "unidades": resumo_unidades},
            headers=headers,
            timeout=25,
        )
        dados_resp = resp.json()
        if not resp.ok or not dados_resp.get("sucesso"):
            raise RuntimeError(f"Falha na API remota ({resp.status_code}): {dados_resp.get('mensagem', resp.text)}")
        print(f"✅ [CENSO] Sincronizado na API remota: {dados_resp}")
        return dados_resp

    engine_pg = create_engine(os.getenv("DATABASE_URL"), pool_pre_ping=True)
    SessionLocal = sessionmaker(bind=engine_pg)
    session = SessionLocal()
    try:
        res = persistir_censo_no_banco(session, resumo_unidades)
        print(
            f"✅ [CENSO] Gravado no banco: {res['unidades_atualizadas']} unidades | "
            f"{res['total_internados']} internados totais."
        )
        return res
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def iniciar_daemon_censo_30min():
    print(f"🏥 Iniciando monitor do Censo em '{PASTA_CENSO}' (ciclo de {INTERVALO_MINUTOS} min)...")
    while True:
        try:
            executar_sincronizacao_censo()
        except Exception as e:
            print(f"❌ Erro no job do censo: {e}")
        time.sleep(INTERVALO_MINUTOS * 60)