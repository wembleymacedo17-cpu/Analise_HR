import re
import unicodedata
from datetime import datetime, timezone
from functools import wraps
from flask import g, jsonify, session
from sqlalchemy import func
from sqlalchemy.orm import selectinload

from app.models.models import PerfilAcesso, PerfilPermissao, Usuario


CATALOGO_PERMISSOES = [
    {
        "grupo": "Faltas & Hora Extra",
        "itens": [
            {
                "codigo": "faltas_analisar",
                "nome": "Análise de Faltas (Operacional)",
                "descricao": "Visualiza e analisa faltas dos Centros de Custo vinculados ao usuário.",
            },
            {
                "codigo": "faltas_visao_global",
                "nome": "Visão Global por Gestor",
                "descricao": "Exibe os cards consolidados de todos os gestores e KPIs globais.",
            },
        ],
    },
    {
        "grupo": "Programação Assistencial",
        "itens": [
            {
                "codigo": "prog_gerar_relatorio",
                "nome": "Programação Assistencial → Gerar Relatório",
                "descricao": "Permite preencher e salvar o dimensionamento por turno (Diurno/Noturno).",
            },
            {
                "codigo": "prog_consultar_relatorios",
                "nome": "Programação Assistencial → Consultar Relatórios",
                "descricao": "Permite consultar e editar relatórios salvos na pasta por data.",
            },
        ],
    },
    {
        "grupo": "Mapa Assistencial & Integrada",
        "itens": [
            {
                "codigo": "mapa_integrada",
                "nome": "Integrada (Leitos / Colaborador)",
                "descricao": "Mapa por andar com régua Leitos/Colab e ação de Emprestar/Receber colaborador.",
            },
            {
                "codigo": "mapa_executivo",
                "nome": "Mapa Assistencial Executivo",
                "descricao": "Visão executiva com ocupação, Pac/Colab, Estrutura por Andar e Matriz de Criticidade.",
            },
        ],
    },
    {
        "grupo": "Ocorrências & Histórico",
        "itens": [
            {
                "codigo": "mapa_registrar_ocorrencia",
                "nome": "Registrar Ocorrência na Unidade",
                "descricao": "Libera o botão Registro de Ocorrência dentro do modal de cada unidade no Mapa.",
            },
            {
                "codigo": "ocorrencia_cc_externo",
                "nome": "Registro Ocorrência (Fora HCM/HB)",
                "descricao": "Botão no menu lateral para registrar ocorrências em CCs não mapeados (ex.: Copa).",
            },
            {
                "codigo": "historico_ocorrencias",
                "nome": "Histórico de Ocorrência",
                "descricao": "Acesso à tela de histórico consolidado de ocorrências por data.",
            },
        ],
    },
    {
        "grupo": "Mural & Condutas",
        "itens": [
            {
                "codigo": "mural_mensagens_ver",
                "nome": "Mural: Visualizar Caixa de Mensagens",
                "descricao": "Permite acessar a caixa de mensagens e receber notificações direcionadas ao perfil ou Centros de Custo vinculados.",
            },
            {
                "codigo": "mural_mensagens_enviar",
                "nome": "Mural: Enviar e Responder Mensagens",
                "descricao": "Permite publicar avisos direcionados a perfis e responder/comentar nos cards do mural.",
            },
            {
                "codigo": "mural_conduta_aplicar",
                "nome": "Mural: Aplicar Conduta",
                "descricao": "Permite executar a ação descrita em um card de conduta declarada (ex.: empréstimo/recebimento) direto pelo mural.",
            },
            {
                "codigo": "chat_grupo_enviar",
                "nome": "Chat: Enviar Mensagens em Grupo (Perfis)",
                "descricao": "Habilita o botão Grupos no chat para disparar mensagens para todos os usuários de um perfil.",
            },
        ],
    },
    {
        "grupo": "Aprovações & Administração",
        "itens": [
            {
                "codigo": "solicitacoes_he_aprovar",
                "nome": "Solicitações de HE (Aprovar / Recusar)",
                "descricao": "Exibe o botão Solicitações de HE e inclui o usuário na lista de aprovadores.",
            },
            {
                "codigo": "convites_acesso",
                "nome": "Convites de Acesso",
                "descricao": "Permite gerar e reenviar convites de primeiro acesso.",
            },
            {
                "codigo": "gestao_perfis",
                "nome": "Gestão de Perfis",
                "descricao": "Gerencia usuários, setores vinculados e criação de perfis personalizados.",
            },
            {
                "codigo": "integracao_senior",
                "nome": "Integração Senior (ETL & SQL)",
                "descricao": "Acesso aos agendadores ETL, logs e Console SQL Read-Only.",
            },
            {
                "codigo": "dashboard_powerbi",
                "nome": "Dashboard",
                "descricao": "Exibe o botão Dashboard (Power BI) no menu lateral.",
            },
            {
                "codigo": "configuracao_global",
                "nome": "Configuração Global",
                "descricao": "Acesso ao hub de papéis, calibragem de leitos, mapeamento de CCs e condutas.",
            },
        ],
    },
]

CODIGOS_PERMISSOES_VALIDOS = {
    item["codigo"]
    for grp in CATALOGO_PERMISSOES
    for item in grp["itens"]
}

PERMISSOES_PADRAO_GESTOR = [
    "faltas_analisar",
    "prog_gerar_relatorio",
    "prog_consultar_relatorios",
    "mapa_integrada",
]

PERMISSOES_PADRAO_ROOT = sorted(list(CODIGOS_PERMISSOES_VALIDOS))


def gerar_codigo_perfil(nome: str) -> str:
    nfd = unicodedata.normalize("NFD", str(nome or "").strip().upper())
    sem_acento = "".join(c for c in nfd if unicodedata.category(c) != "Mn")
    slug = re.sub(r"[^A-Z0-9]+", "_", sem_acento).strip("_")
    return (slug or "PERFIL")[:55]


def garantir_perfis_sistema(db) -> dict[str, PerfilAcesso]:
    """Garante os perfis base ROOT e GESTOR e vincula usuários legados que ainda não têm perfil_id."""
    perfis_existentes = {
        p.codigo: p
        for p in db.query(PerfilAcesso).options(selectinload(PerfilAcesso.permissoes)).all()
    }
    agora = datetime.now(timezone.utc)
    alterou = False

    if "ROOT" not in perfis_existentes:
        p_root = PerfilAcesso(
            codigo="ROOT",
            nome="Administrador (ROOT)",
            descricao="Acesso total a todos os módulos, setores e configurações do sistema.",
            escopo_global=True,
            is_superadmin=True,
            is_sistema=True,
            ativo=True,
            criado_em=agora,
            atualizado_em=agora,
        )
        db.add(p_root)
        db.flush()
        for cod in PERMISSOES_PADRAO_ROOT:
            db.add(PerfilPermissao(perfil_id=p_root.id, permissao_codigo=cod))
        perfis_existentes["ROOT"] = p_root
        alterou = True

    if "GESTOR" not in perfis_existentes:
        p_gestor = PerfilAcesso(
            codigo="GESTOR",
            nome="Gestor Operacional",
            descricao="Análise de faltas, Programação Assistencial e visão Integrada dos setores vinculados.",
            escopo_global=False,
            is_superadmin=False,
            is_sistema=True,
            ativo=True,
            criado_em=agora,
            atualizado_em=agora,
        )
        db.add(p_gestor)
        db.flush()
        for cod in PERMISSOES_PADRAO_GESTOR:
            db.add(PerfilPermissao(perfil_id=p_gestor.id, permissao_codigo=cod))
        perfis_existentes["GESTOR"] = p_gestor
        alterou = True

    # Migra automaticamente usuários antigos sem perfil_id
    p_root_id = perfis_existentes["ROOT"].id
    p_gestor_id = perfis_existentes["GESTOR"].id

    upd_root = (
        db.query(Usuario)
        .filter(Usuario.perfil_id.is_(None), func.upper(Usuario.role) == "ROOT")
        .update({"perfil_id": p_root_id}, synchronize_session=False)
    )
    upd_gestor = (
        db.query(Usuario)
        .filter(Usuario.perfil_id.is_(None), func.upper(Usuario.role) != "ROOT")
        .update({"perfil_id": p_gestor_id}, synchronize_session=False)
    )

    if alterou or upd_root or upd_gestor:
        db.commit()

    return perfis_existentes


def carregar_contexto_permissoes_usuario(db) -> None:
    """Popula g.permissoes, g.escopo_global e g.is_superadmin para a requisição atual."""
    g.permissoes = set()
    g.escopo_global = False
    g.is_superadmin = False
    g.perfil_nome = ""

    uid = session.get("usuario_id")
    if not uid:
        return

    user = (
        db.query(Usuario)
        .options(
            selectinload(Usuario.perfil_acesso).selectinload(PerfilAcesso.permissoes)
        )
        .filter(Usuario.id == int(uid))
        .first()
    )
    if not user:
        return

    role_legado = (user.role or "GESTOR").upper()

    if user.perfil_acesso and user.perfil_acesso.ativo:
        pa = user.perfil_acesso
        g.perfil_nome = pa.nome
        g.escopo_global = bool(pa.escopo_global or pa.is_superadmin)
        g.is_superadmin = bool(pa.is_superadmin)
        if pa.is_superadmin:
            g.permissoes = set(CODIGOS_PERMISSOES_VALIDOS)
        else:
            g.permissoes = {pp.permissao_codigo for pp in pa.permissoes}
    else:
        # Fallback seguro caso o usuário ainda não tenha sido vinculado
        if role_legado == "ROOT":
            g.perfil_nome = "Administrador (ROOT)"
            g.escopo_global = True
            g.is_superadmin = True
            g.permissoes = set(CODIGOS_PERMISSOES_VALIDOS)
        else:
            g.perfil_nome = "Gestor Operacional"
            g.escopo_global = False
            g.is_superadmin = False
            g.permissoes = set(PERMISSOES_PADRAO_GESTOR)


def tem_permissao(codigo: str) -> bool:
    if getattr(g, "is_superadmin", False):
        return True
    perms = getattr(g, "permissoes", None)
    if perms is None:
        return session.get("usuario_perfil") == "ROOT"
    return codigo in perms


def tem_alguma_permissao(*codigos: str) -> bool:
    return any(tem_permissao(c) for c in codigos)


def usuario_tem_escopo_global() -> bool:
    if getattr(g, "is_superadmin", False) or getattr(g, "escopo_global", False):
        return True
    return session.get("usuario_perfil") == "ROOT"


def requer_permissao(*codigos: str):
    """Decorator para proteger rotas da API por uma ou mais permissões (OR)."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not session.get("usuario_id"):
                return jsonify({"sucesso": False, "mensagem": "Não autenticado."}), 401
            if not tem_alguma_permissao(*codigos):
                return jsonify({"sucesso": False, "mensagem": "Seu perfil não possui permissão para este recurso."}), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator