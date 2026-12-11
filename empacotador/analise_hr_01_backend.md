# Contexto do Projeto: Analise_Hr — Backend & Banco
- **Gerado em:** 11/12/2026 08:37
- **Total de arquivos:** 18 (.py: 18)

## Estrutura de Diretórios
```text
Analise_Hr/
├── app/
    └── __init__.py
    ├── controllers/
        └── __init__.py
        └── api_routes.py
    ├── models/
        └── __init__.py
        └── models.py
    ├── services/
        └── __init__.py
        └── conector_oracle.py
        └── cookie_service.py
        └── etl_censo_local.py
        └── etl_estrutura.py
        └── etl_faltas.py
        └── notificador_email.py
        └── permissoes_service.py
        └── queries_senior.py
        └── scheduler_service.py
        └── transacao_service.py
    ├── views/
        └── __init__.py
└── run.py
```

---

## Código-Fonte Completo

### Arquivo: `app/__init__.py`
```python
import os
from flask import Flask, render_template, session, redirect, url_for, request, g, send_file
from dotenv import load_dotenv
from werkzeug.middleware.proxy_fix import ProxyFix
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.services.cookie_service import CookieService
from app.services.permissoes_service import (
        carregar_contexto_permissoes_usuario,
        tem_permissao,
        tem_alguma_permissao,
        usuario_tem_escopo_global,
    )

raiz_projeto = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
env_path = os.path.join(raiz_projeto, '.env')

if os.path.exists(env_path):
    load_dotenv(env_path)
else:
    load_dotenv()

database_url = os.getenv('DATABASE_URL')
if not database_url:
    raise ValueError(f"DATABASE_URL não configurada em: {env_path}")

if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)

engine = create_engine(
    database_url,
    pool_size=int(os.getenv('DB_POOL_SIZE', 5)),
    max_overflow=int(os.getenv('DB_MAX_OVERFLOW', 5)),
    pool_recycle=300,
    pool_pre_ping=True,
)
SessionLocal = sessionmaker(bind=engine)


def get_db():
    if 'db' not in g:
        g.db = SessionLocal()
    return g.db


def create_app():
    base_dir = os.path.abspath(os.path.dirname(__file__))
    template_dir = os.path.join(base_dir, 'views', 'html')
    static_dir = os.path.join(base_dir, 'views')

    app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)

    CookieService.configurar_seguranca_sessao(app)
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)

    @app.before_request
    def verificar_seguranca_sessao():
        rotas_publicas = {
            '/login', '/primeiro-acesso', '/api/login',
            '/api/primeiro-acesso', '/api/verificar-sessao', '/logo-funfarme'
        }
        if request.path.startswith('/static/') or request.path in rotas_publicas:
            return None

        if 'usuario_id' not in session:
            if request.path.startswith('/api/'):
                return {'sucesso': False, 'sessao_expirada': True, 'mensagem': 'Sessão encerrada.'}, 401
            return redirect(url_for('login_page'))

        db = get_db()
        valida, motivo, mensagem = CookieService.validar_sessao_unica_e_atividade(db)
        if not valida:
            if request.path.startswith('/api/'):
                return {
                    'sucesso': False,
                    'sessao_expirada': True,
                    'motivo': motivo,
                    'mensagem': mensagem,
                }, 401
            return redirect(url_for('login_page', motivo=motivo))

    @app.teardown_appcontext
    def fechar_sessao_db(exception=None):
        db = g.pop('db', None)
        if db is not None:
            db.close()

    @app.after_request
    def adicionar_cabecalhos_no_cache(response):
        if not request.path.startswith('/static/'):
            response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
            response.headers['Pragma'] = 'no-cache'
            response.headers['Expires'] = '0'
        return response

    @app.route('/logo-funfarme')
    def logo_funfarme():
        img_dir = os.path.join(base_dir, 'views', 'img')
        if os.path.isdir(img_dir):
            for arquivo in os.listdir(img_dir):
                if arquivo.lower().startswith('logo_funfarme'):
                    return send_file(os.path.join(img_dir, arquivo))
        return '', 404

    # ==========================================================================
    # ROTAS DE PÁGINAS (VIEWS HTML)
    # ==========================================================================
    @app.route('/')
    def index():
        if 'usuario_id' not in session:
            return redirect(url_for('login_page'))
        return render_template(
            'index.html',
            usuario=session.get('usuario_nome'),
            cracha=session.get('cracha'),
            perfil=session.get('usuario_perfil')
        )

    @app.route('/login')
    def login_page():
        return render_template('login.html')

    @app.route('/primeiro-acesso')
    def primeiro_acesso_page():
        return render_template('primeiro_acesso.html')

    @app.route('/logout')
    def logout():
        db = get_db()
        resp = redirect(url_for('login_page'))
        return CookieService.encerrar_sessao(db=db, response=resp)

    @app.route('/convites')
    def convites_page():
        if session.get('usuario_perfil') != 'ROOT':
            return redirect(url_for('index'))
        return render_template('convites.html')

    @app.route('/dashboard')
    def dashboard_page():
        if session.get('usuario_perfil') != 'ROOT':
            return redirect(url_for('index'))
        return render_template('dashboard.html')

    from app.controllers.api_routes import api_bp
    app.register_blueprint(api_bp)


    @app.before_request
    def _injetar_permissoes_requisicao():
        if "usuario_id" in session:
            carregar_contexto_permissoes_usuario(get_db())

    @app.context_processor
    def _injetar_helpers_jinja_permissoes():
        return {
            "tem_perm": tem_permissao,
            "tem_alguma_perm": tem_alguma_permissao,
            "escopo_global_ativo": usuario_tem_escopo_global,
        }

    return app
```

### Arquivo: `app/controllers/__init__.py`
```python
# (Arquivo vazio)
```

### Arquivo: `app/controllers/api_routes.py`
```python
import hashlib
import secrets
from datetime import datetime, timedelta, timezone
from flask import Blueprint, jsonify, request, session
from sqlalchemy import func, or_
from sqlalchemy.orm import joinedload, selectinload, aliased
from werkzeug.security import check_password_hash, generate_password_hash
import json
from app import get_db
import unicodedata
from sqlalchemy.dialects.postgresql import insert as pg_insert

from app.services.permissoes_service import (
    CATALOGO_PERMISSOES,
    CODIGOS_PERMISSOES_VALIDOS,
    gerar_codigo_perfil,
    garantir_perfis_sistema,
    tem_permissao,
    tem_alguma_permissao,
    usuario_tem_escopo_global,
    requer_permissao,
)


# ---------------------------------------------------------------------------------------------------------------------
from app.models.models import (
    Colaborador, CentroCusto, Cargo, Usuario, UsuarioCentroCusto,
    ConviteAcesso, ConviteCentroCusto, OcorrenciaFalta, AnaliseFalta,
    LogEnvioEmail, HistoricoAnaliseDesfeita,
    CensoInternacaoUnidade, ProgramacaoAssistencial, RemanejamentoAssistencial, LeitoFisicoUnidade,
    CoordenadorSupervisor, MapaAssistencialUnidadeConfig, OcorrenciaCondutaAssistencial,
    CondutaAssistencialCatalogo, AgrupamentoAssistencialUnidade, SolicitacaoHoraExtra,
    PerfilAcesso, PerfilPermissao
)
# ---------------------------------------------------------------------------------------------------------------------
from app.services.etl_estrutura import ETLEstruturaSenior
from app.services.etl_faltas import ETLFaltasDiario
from app.services.notificador_email import NotificadorEmail
from app.services.cookie_service import CookieService
import re
from sqlalchemy import func, or_, text, select
from app.services.etl_censo_local import persistir_censo_no_banco
# ---------------------------------------------------------------------------------------------------------------------
from app.services.scheduler_service import (
    executar_task_faltas,
    executar_task_estrutura,
    executar_task_censo,
    iniciar_agendador_tarefa,
    parar_agendador_tarefa,
    obter_status_agendadores,
    obter_logs_terminal,
    limpar_logs_terminal,
    registrar_log,
)
# ---------------------------------------------------------------------------------------------------------------------
from app.services.queries_senior import PALAVRAS_PROIBIDAS_SQL, LISTA_COORDENACAO, LISTA_PLANTAO_ADM, CONDUTAS_SEED_INICIAL
import os


api_bp = Blueprint('api', __name__, url_prefix='/api')


def _obter_ccs_usuario(db, usuario_id: int) -> list[int]:
    rows = (
        db.query(UsuarioCentroCusto.centro_custo_id)
        .filter(UsuarioCentroCusto.usuario_id == usuario_id)
        .all()
    )
    return [r[0] for r in rows]


def _expirar_convites_vencidos(db, colaborador_id: int | None = None):
    agora = datetime.now(timezone.utc)
    q = db.query(ConviteAcesso).filter(
        ConviteAcesso.status == 'DISPONIVEL',
        ConviteAcesso.expira_em < agora
    )
    if colaborador_id is not None:
        q = q.filter(ConviteAcesso.colaborador_id == colaborador_id)
    q.update({'status': 'EXPIRADO'}, synchronize_session=False)


def _normalizar_utc(dt: datetime) -> datetime:
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt


# ==============================================================================
# AUTENTICAÇÃO E PRIMEIRO ACESSO
# ==============================================================================
@api_bp.route('/login', methods=['POST'])
def login_api():
    data = request.json or {}
    cracha = str(data.get('cracha', '')).strip()
    senha = str(data.get('senha', '')).strip()

    if not cracha or not senha:
        return jsonify({'sucesso': False, 'mensagem': 'Informe o crachá e a senha.'}), 400

    db = get_db()
    row = (
        db.query(
            Usuario.id,
            Usuario.senha_hash,
            Usuario.role,
            Usuario.ativo,
            Colaborador.nome,
            Colaborador.cracha
        )
        .join(Colaborador, Usuario.colaborador_id == Colaborador.id)
        .filter(Colaborador.cracha == cracha, Colaborador.ativo.is_(True))
        .first()
    )

    if not row or not row.ativo or not row.senha_hash or not check_password_hash(row.senha_hash, senha):
        return jsonify({'sucesso': False, 'mensagem': 'Crachá ou senha incorretos.'}), 401

    CookieService.iniciar_sessao_usuario(db, row)

    return jsonify({
        'sucesso': True,
        'mensagem': 'Login efetuado com sucesso!',
        'usuario': {
            'id': row.id,
            'nome': row.nome,
            'cracha': row.cracha,
            'perfil': session['usuario_perfil']
        }
    }), 200


@api_bp.route('/logout', methods=['POST', 'GET'])
def logout_api():
    db = get_db()
    resp = jsonify({'sucesso': True, 'mensagem': 'Sessão encerrada com sucesso.'})
    CookieService.encerrar_sessao(db=db, response=resp)
    return resp, 200


@api_bp.route('/verificar-sessao', methods=['GET'])
def verificar_sessao_api():
    if 'usuario_id' not in session:
        return jsonify({'sucesso': False, 'sessao_expirada': True, 'motivo': 'expirada'}), 401

    db = get_db()
    valida, motivo, mensagem = CookieService.verificar_apenas_status(db)
    if not valida:
        return jsonify({
            'sucesso': False,
            'sessao_expirada': True,
            'motivo': motivo,
            'mensagem': mensagem,
        }), 401

    return jsonify({'sucesso': True}), 200


@api_bp.route('/primeiro-acesso', methods=['POST'])
def primeiro_acesso_api():
    data = request.json or {}
    codigo_raw = str(data.get('codigo_convite', '')).strip().upper()
    cpf = ''.join(filter(str.isdigit, str(data.get('cpf', '')))).zfill(11)
    nova_senha = str(data.get('senha', '')).strip()

    if not codigo_raw or len(cpf) != 11 or len(nova_senha) < 6:
        return jsonify({'sucesso': False, 'mensagem': 'Preencha todos os campos (senha mínima de 6 caracteres).'}), 400

    db = get_db()
    try:
        perfis_sys = garantir_perfis_sistema(db)
        codigo_hash = hashlib.sha256(codigo_raw.encode('utf-8')).hexdigest()
        agora = datetime.now(timezone.utc)

        convite = (
            db.query(ConviteAcesso)
            .filter(ConviteAcesso.codigo_hash == codigo_hash)
            .with_for_update()
            .first()
        )

        if not convite or convite.status != 'DISPONIVEL' or _normalizar_utc(convite.expira_em) < agora:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Código de convite inválido, já utilizado ou expirado.'}), 400

        colab_cpf = (
            db.query(Colaborador.cpf)
            .filter(Colaborador.id == convite.colaborador_id)
            .scalar()
        )
        if not colab_cpf or colab_cpf.strip().zfill(11) != cpf:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'O CPF informado não corresponde ao titular do convite.'}), 400

        perfil_destino = None
        if convite.perfil_id:
            perfil_destino = db.query(PerfilAcesso).filter(
                PerfilAcesso.id == convite.perfil_id,
                PerfilAcesso.ativo.is_(True),
            ).first()
        if not perfil_destino:
            perfil_destino = perfis_sys['GESTOR']

        role_legado = 'ROOT' if perfil_destino.is_superadmin else 'GESTOR'

        usuario = db.query(Usuario).filter(Usuario.colaborador_id == convite.colaborador_id).first()
        if not usuario:
            usuario = Usuario(
                colaborador_id=convite.colaborador_id,
                senha_hash=generate_password_hash(nova_senha),
                role=role_legado,
                perfil_id=perfil_destino.id,
                ativo=True
            )
            db.add(usuario)
            db.flush()
        else:
            usuario.senha_hash = generate_password_hash(nova_senha)
            usuario.role = role_legado
            usuario.perfil_id = perfil_destino.id
            usuario.ativo = True

        ccs_convite = [
            r[0] for r in db.query(ConviteCentroCusto.centro_custo_id)
            .filter(ConviteCentroCusto.convite_id == convite.id)
            .all()
        ]
        ccs_atuais = set(_obter_ccs_usuario(db, usuario.id))

        novos_vinculos = [
            UsuarioCentroCusto(usuario_id=usuario.id, centro_custo_id=cc_id)
            for cc_id in ccs_convite
            if cc_id not in ccs_atuais
        ]
        if novos_vinculos:
            db.bulk_save_objects(novos_vinculos)

        convite.status = 'UTILIZADO'
        convite.utilizado_em = agora
        db.commit()

        return jsonify({'sucesso': True, 'mensagem': 'Acesso ativado com sucesso!'}), 200

    except Exception as e:
        db.rollback()
        print(f"❌ [ERRO PRIMEIRO ACESSO] {e}")
        return jsonify({'sucesso': False, 'mensagem': f'Erro interno ao ativar acesso: {str(e)}'}), 500


@api_bp.route('/meu-perfil', methods=['GET'])
def obter_meu_perfil_api():
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    try:
        garantir_perfis_sistema(db)
        user_obj = (
            db.query(Usuario)
            .options(
                joinedload(Usuario.colaborador),
                joinedload(Usuario.perfil_acesso).selectinload(PerfilAcesso.permissoes),
            )
            .filter(Usuario.id == int(id_user))
            .first()
        )
        if not user_obj:
            return jsonify({'sucesso': False, 'mensagem': 'Usuário não encontrado.'}), 404

        colab_row = user_obj.colaborador
        pa = user_obj.perfil_acesso

        ccs_rows = (
            db.query(
                CentroCusto.id,
                CentroCusto.codigo_cc,
                CentroCusto.nome,
            )
            .join(
                UsuarioCentroCusto,
                UsuarioCentroCusto.centro_custo_id == CentroCusto.id,
            )
            .filter(
                UsuarioCentroCusto.usuario_id == int(id_user),
                CentroCusto.ativo.is_(True),
            )
            .order_by(CentroCusto.nome.asc())
            .all()
        )

        ccs_vinculados = [
            {
                'id': r.id,
                'codigo_cc': r.codigo_cc,
                'nome': r.nome,
                'label': f"{r.codigo_cc} - {r.nome}",
            }
            for r in ccs_rows
        ]

        cc_lotacao = None
        if colab_row and colab_row.centro_custo_id:
            cc_lot_row = (
                db.query(CentroCusto.codigo_cc, CentroCusto.nome)
                .filter(CentroCusto.id == colab_row.centro_custo_id)
                .first()
            )
            if cc_lot_row:
                cc_lotacao = f"{cc_lot_row.codigo_cc} - {cc_lot_row.nome}"

        permissoes_lista = (
            sorted(list(CODIGOS_PERMISSOES_VALIDOS))
            if (pa and pa.is_superadmin)
            else sorted([pp.permissao_codigo for pp in (pa.permissoes if pa else [])])
        )

        return jsonify({
            'sucesso': True,
            'perfil': {
                'id': user_obj.id,
                'nome': colab_row.nome if colab_row else session.get('usuario_nome'),
                'cracha': colab_row.cracha if colab_row else session.get('cracha'),
                'role': (user_obj.role or 'GESTOR').upper(),
                'perfil_id': pa.id if pa else None,
                'perfil_nome': pa.nome if pa else ('Administrador (ROOT)' if user_obj.role == 'ROOT' else 'Gestor Operacional'),
                'escopo_global': bool(pa.escopo_global or pa.is_superadmin) if pa else (user_obj.role == 'ROOT'),
                'is_superadmin': bool(pa.is_superadmin) if pa else (user_obj.role == 'ROOT'),
                'permissoes': permissoes_lista,
                'cc_lotacao': cc_lotacao,
                'centros_custo': ccs_vinculados,
            }
        }), 200
    except Exception as e:
        print(f"❌ [ERRO MEU PERFIL] {e}")
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao buscar perfil: {str(e)}'}), 500


@api_bp.route('/meu-perfil/alterar-senha', methods=['PUT'])
def alterar_propria_senha_api():
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    data = request.json or {}
    cpf_digits = ''.join(filter(str.isdigit, str(data.get('cpf', ''))))
    senha_antiga = str(data.get('senha_antiga') or '').strip()
    nova_senha = str(data.get('nova_senha') or '').strip()
    confirmar_senha = str(data.get('confirmar_senha') or '').strip()

    if not cpf_digits or not senha_antiga or not nova_senha or not confirmar_senha:
        return jsonify({'sucesso': False, 'mensagem': 'Preencha todos os campos obrigatórios.'}), 400

    if nova_senha != confirmar_senha:
        return jsonify({'sucesso': False, 'mensagem': 'Senha não combina'}), 400

    if len(nova_senha) < 6:
        return jsonify({'sucesso': False, 'mensagem': 'A nova senha deve ter no mínimo 6 caracteres.'}), 400

    db = get_db()
    try:
        usuario_obj = (
            db.query(Usuario)
            .filter(Usuario.id == int(id_user))
            .with_for_update()
            .first()
        )
        if not usuario_obj:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Usuário não encontrado.'}), 404

        colab_row = (
            db.query(Colaborador.cpf)
            .filter(Colaborador.id == usuario_obj.colaborador_id)
            .first()
        )
        if not colab_row:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Colaborador não encontrado.'}), 404

        cpf_db_digits = ''.join(filter(str.isdigit, str(colab_row.cpf or '')))
        cpf_informado_11 = cpf_digits.zfill(11)
        cpf_db_11 = cpf_db_digits.zfill(11) if cpf_db_digits else ''

        if cpf_db_digits != cpf_digits and cpf_db_11 != cpf_informado_11:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Cpf não conforme'}), 400

        if not usuario_obj.senha_hash or not check_password_hash(usuario_obj.senha_hash, senha_antiga):
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Senha não confere'}), 400

        usuario_obj.senha_hash = generate_password_hash(nova_senha)
        db.commit()

        return jsonify({'sucesso': True, 'mensagem': 'Senha alterada com sucesso!'}), 200
    except Exception as e:
        db.rollback()
        print(f"❌ [ERRO ALTERAR SENHA] {e}")
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao alterar senha: {str(e)}'}), 500


# ==============================================================================
# BUSCA DE COLABORADOR PARA COBERTURA & TRANSFERÊNCIA DE CENTRO DE CUSTO
# ==============================================================================
def _filtro_busca_colaborador(termo: str):
    """Crachá numérico -> prefixo; texto -> nome/crachá contendo o termo.
    Escapa % e _ para que não virem curingas (o que anularia o índice trigram)."""
    t = termo.replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_')
    if termo.isdigit():
        return Colaborador.cracha.like(f'{t}%', escape='\\')
    return or_(
        Colaborador.nome.ilike(f'%{t}%', escape='\\'),
        Colaborador.cracha.ilike(f'%{t}%', escape='\\'),
    )


@api_bp.route('/colaboradores/buscar', methods=['GET'])
def buscar_colaboradores_cobertura():
    if not session.get('usuario_id'):
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    termo = str(request.args.get('q', '')).strip()[:50]
    data_str = str(request.args.get('data', '')).strip()
    if len(termo) < 2:
        return jsonify({'sucesso': True, 'colaboradores': []}), 200

    db = get_db()
    filtro = _filtro_busca_colaborador(termo)

    rows = (
        db.query(
            Colaborador.id,
            Colaborador.cracha,
            Colaborador.nome,
            Colaborador.sexo,
            CentroCusto.id.label('centro_custo_id'),
            CentroCusto.codigo_cc,
            CentroCusto.nome.label('centro_custo_nome')
        )
        .join(CentroCusto, Colaborador.centro_custo_id == CentroCusto.id)
        .filter(Colaborador.ativo.is_(True), filtro)
        .order_by(Colaborador.nome.asc())
        .limit(15)
        .all()
    )

    alocacoes_map = {}
    if data_str and rows:
        try:
            data_dt = datetime.strptime(data_str, '%d/%m/%Y').date()
            colab_ids = [r.id for r in rows]
            FaltanteColab = aliased(Colaborador)

            coberturas_existentes = (
                db.query(
                    AnaliseFalta.cobridor_colaborador_id,
                    FaltanteColab.nome.label('faltante_nome'),
                    CentroCusto.nome.label('setor_falta')
                )
                .join(OcorrenciaFalta, AnaliseFalta.ocorrencia_id == OcorrenciaFalta.id)
                .join(FaltanteColab, OcorrenciaFalta.colaborador_id == FaltanteColab.id)
                .join(CentroCusto, OcorrenciaFalta.centro_custo_id == CentroCusto.id)
                .filter(
                    OcorrenciaFalta.data_ocorrencia == data_dt,
                    AnaliseFalta.cobridor_colaborador_id.in_(colab_ids)
                )
                .all()
            )
            for cob in coberturas_existentes:
                alocacoes_map.setdefault(cob.cobridor_colaborador_id, []).append({
                    'faltante_nome': cob.faltante_nome,
                    'setor_falta': cob.setor_falta
                })
        except ValueError:
            pass

    return jsonify({
        'sucesso': True,
        'colaboradores': [
            {
                'id': r.id,
                'cracha': r.cracha,
                'nome': r.nome,
                'sexo': r.sexo,
                'centro_custo_id': r.centro_custo_id,
                'codigo_cc': r.codigo_cc,
                'centro_custo': r.centro_custo_nome,
                'coberturas_no_dia': alocacoes_map.get(r.id, [])
            }
            for r in rows
        ]
    }), 200


@api_bp.route('/centros-custo/transferencia', methods=['GET'])
@api_bp.route('/meus-centros-custo', methods=['GET'])
def listar_ccs_para_transferencia():
    """Retorna todos os CCs ativos (destino) e os CCs vinculados ao usuário logado."""
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    todos_ccs = (
        db.query(CentroCusto.id, CentroCusto.codigo_cc, CentroCusto.nome)
        .filter(CentroCusto.ativo.is_(True))
        .order_by(CentroCusto.nome.asc())
        .all()
    )

    eh_global = usuario_tem_escopo_global()
    meus_cc_ids = [] if eh_global else _obter_ccs_usuario(db, id_user)
    ccs_vinculados = (
        todos_ccs
        if eh_global
        else [c for c in todos_ccs if c.id in set(meus_cc_ids)]
    )

    return jsonify({
        'sucesso': True,
        'meus_cc_ids': meus_cc_ids,
        'centros_custo': [{'id': c.id, 'codigo_cc': c.codigo_cc, 'nome': c.nome} for c in ccs_vinculados],
        'todos_centros_custo': [{'id': c.id, 'codigo_cc': c.codigo_cc, 'nome': c.nome} for c in todos_ccs]
    }), 200


@api_bp.route('/ocorrencias/buscar-externa', methods=['GET'])
@api_bp.route('/faltas/externas', methods=['GET'])
def buscar_ocorrencia_externa():
    """Permite ao gestor localizar colaboradores (com faltas pendentes/analisadas) de outros CCs para puxá-los."""
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    termo = str(request.args.get('q', '')).strip()[:50]
    if len(termo) < 2:
        return jsonify({'sucesso': True, 'ocorrencias': [], 'faltas': []}), 200

    db = get_db()
    por_colab = OcorrenciaFalta.colaborador_id

    query = (
        db.query(
            OcorrenciaFalta.id.label('id'),
            OcorrenciaFalta.data_ocorrencia.label('data_ocorrencia'),
            OcorrenciaFalta.centro_custo_id.label('centro_custo_id'),
            Colaborador.id.label('colaborador_id'),
            Colaborador.cracha.label('cracha'),
            Colaborador.nome.label('colaborador_nome'),
            Colaborador.sexo.label('sexo'),
            Cargo.titulo.label('cargo_titulo'),
            CentroCusto.codigo_cc.label('codigo_cc'),
            CentroCusto.nome.label('centro_custo_nome'),
            func.count(OcorrenciaFalta.id).over(partition_by=por_colab).label('qtd_faltas'),
            func.count(OcorrenciaFalta.id)
                .filter(OcorrenciaFalta.status == 'ANALISADA')
                .over(partition_by=por_colab).label('qtd_analisadas'),
            func.row_number().over(
                partition_by=por_colab,
                order_by=(OcorrenciaFalta.data_ocorrencia.desc(), OcorrenciaFalta.id.desc()),
            ).label('rn'),
        )
        .join(Colaborador, OcorrenciaFalta.colaborador_id == Colaborador.id)
        .join(CentroCusto, OcorrenciaFalta.centro_custo_id == CentroCusto.id)
        .outerjoin(Cargo, Colaborador.cargo_id == Cargo.id)
        .filter(_filtro_busca_colaborador(termo))
    )

    if not usuario_tem_escopo_global():
        meus_ccs = select(UsuarioCentroCusto.centro_custo_id).where(
            UsuarioCentroCusto.usuario_id == id_user
        )
        query = query.filter(OcorrenciaFalta.centro_custo_id.notin_(meus_ccs))

    sub = query.subquery()
    rows = (
        db.query(sub)
        .filter(sub.c.rn == 1)
        .order_by(sub.c.data_ocorrencia.desc(), sub.c.colaborador_id.asc())
        .limit(15)
        .all()
    )

    itens = [
        {
            'id': r.id,
            'colaborador_id': r.colaborador_id,
            'cracha': r.cracha,
            'colaborador_nome': r.colaborador_nome,
            'sexo': r.sexo,
            'cargo': r.cargo_titulo or '---',
            'data_ocorrencia': r.data_ocorrencia.strftime('%d/%m/%Y'),
            'centro_custo_id': r.centro_custo_id,
            'codigo_cc': r.codigo_cc,
            'centro_custo': r.centro_custo_nome,
            'qtd_faltas': r.qtd_faltas,
            'qtd_pendentes': r.qtd_faltas - r.qtd_analisadas,
            'qtd_analisadas': r.qtd_analisadas,
        }
        for r in rows
    ]

    return jsonify({
        'sucesso': True,
        'ocorrencias': itens,
        'faltas': itens
    }), 200


def _mapa_colaboradores_movimentados(db, colaborador_ids: set[int]) -> dict[int, dict]:
    """Identifica colaboradores que tiveram movimentação de Centro de Custo e guarda o CC de origem."""
    if not colaborador_ids:
        return {}
    rows = (
        db.query(
            HistoricoAnaliseDesfeita.colaborador_id,
            HistoricoAnaliseDesfeita.centro_custo_id,
            HistoricoAnaliseDesfeita.motivo,
            HistoricoAnaliseDesfeita.desfeito_em,
            CentroCusto.codigo_cc,
            CentroCusto.nome.label('cc_nome'),
        )
        .join(CentroCusto, HistoricoAnaliseDesfeita.centro_custo_id == CentroCusto.id)
        .filter(
            HistoricoAnaliseDesfeita.colaborador_id.in_(colaborador_ids),
            HistoricoAnaliseDesfeita.motivo.ilike("Transferência de Centro de Custo%"),
        )
        .order_by(HistoricoAnaliseDesfeita.desfeito_em.desc())
        .all()
    )
    mapa = {}
    for r in rows:
        if r.colaborador_id not in mapa:
            dt_fmt = (r.desfeito_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if r.desfeito_em else ''
            mapa[r.colaborador_id] = {
                'detalhe': f"Origem: {r.codigo_cc} - {r.cc_nome} • {r.motivo} ({dt_fmt})",
                'cc_origem_id': r.centro_custo_id,
                'cc_origem_nome': f"{r.codigo_cc} - {r.cc_nome}",
            }
    return mapa


@api_bp.route('/faltas/<int:ocorrencia_id>/mover-cc', methods=['PUT'])
def mover_centro_custo_ocorrencia(ocorrencia_id):
    """Move o colaborador e todas as faltas dele para o novo Centro de Custo, registrando a movimentação e desfazendo análises se houver."""
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    data = request.json or {}
    novo_cc_id = data.get('novo_centro_custo_id') or data.get('centro_custo_id')
    atualizar_cadastro_colab = bool(data.get('atualizar_cadastro_colaborador', True))

    if not novo_cc_id:
        return jsonify({'sucesso': False, 'mensagem': 'Selecione o Centro de Custo de destino.'}), 400

    novo_cc_id = int(novo_cc_id)
    db = get_db()

    try:
        ocorrencia_ref = (
            db.query(OcorrenciaFalta)
            .filter(OcorrenciaFalta.id == ocorrencia_id)
            .with_for_update()
            .first()
        )
        if not ocorrencia_ref:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Ocorrência não encontrada.'}), 404

        cc_destino = (
            db.query(CentroCusto.id, CentroCusto.codigo_cc, CentroCusto.nome)
            .filter(CentroCusto.id == novo_cc_id, CentroCusto.ativo.is_(True))
            .first()
        )
        if not cc_destino:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Centro de Custo de destino inválido.'}), 404

        if not usuario_tem_escopo_global():
            meus_ccs = set(_obter_ccs_usuario(db, id_user))
            origem_eh_meu = ocorrencia_ref.centro_custo_id in meus_ccs
            destino_eh_meu = novo_cc_id in meus_ccs
            if not origem_eh_meu and not destino_eh_meu:
                db.rollback()
                return jsonify({
                    'sucesso': False,
                    'mensagem': 'Você só pode transferir ocorrências saindo do seu setor ou puxando para o seu setor.'
                }), 403

        faltas_colaborador = (
            db.query(OcorrenciaFalta)
            .filter(OcorrenciaFalta.colaborador_id == ocorrencia_ref.colaborador_id)
            .with_for_update()
            .all()
        )

        colab_ref = db.query(Colaborador).filter(Colaborador.id == ocorrencia_ref.colaborador_id).first()
        if all(f.centro_custo_id == novo_cc_id for f in faltas_colaborador) and (
            not colab_ref or colab_ref.centro_custo_id == novo_cc_id
        ):
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'O colaborador e suas faltas já pertencem a este Centro de Custo.'}), 400

        cc_origem_id = ocorrencia_ref.centro_custo_id
        analises_desfeitas = 0
        for falta in faltas_colaborador:
            if falta.status == 'ANALISADA':
                analise_atual = (
                    db.query(AnaliseFalta)
                    .filter(AnaliseFalta.ocorrencia_id == falta.id)
                    .first()
                )
                snapshot = None
                if analise_atual:
                    snapshot = json.dumps({
                        'ausencia_programada': analise_atual.ausencia_programada,
                        'comunicada_2h_antecedencia': analise_atual.comunicada_2h_antecedencia,
                        'autorizado_hora_extra': analise_atual.autorizado_hora_extra,
                        'autorizador_he_nome': analise_atual.autorizador_he_nome,
                        'conseguiu_he_cobertura': analise_atual.conseguiu_he_cobertura,
                        'cobridor_colaborador_id': analise_atual.cobridor_colaborador_id,
                        'redividiu_equipe': analise_atual.redividiu_equipe,
                        'qtd_pacientes': analise_atual.qtd_pacientes,
                        'qtd_colaboradores': analise_atual.qtd_colaboradores,
                        'justificativa_nao_redimensionada': analise_atual.justificativa_nao_redimensionada,
                    }, default=str)

                db.add(HistoricoAnaliseDesfeita(
                    ocorrencia_id=falta.id,
                    colaborador_id=falta.colaborador_id,
                    centro_custo_id=falta.centro_custo_id,
                    data_ocorrencia=falta.data_ocorrencia,
                    desfeito_por_id=id_user,
                    motivo=f"Transferência de Centro de Custo para {cc_destino.codigo_cc} - {cc_destino.nome}",
                    dados_analise_anterior=snapshot,
                ))
                db.query(AnaliseFalta).filter(AnaliseFalta.ocorrencia_id == falta.id).delete(synchronize_session=False)
                falta.status = 'PENDENTE'
                analises_desfeitas += 1

            falta.centro_custo_id = novo_cc_id

        if analises_desfeitas == 0:
            db.add(HistoricoAnaliseDesfeita(
                ocorrencia_id=ocorrencia_ref.id,
                colaborador_id=ocorrencia_ref.colaborador_id,
                centro_custo_id=cc_origem_id,
                data_ocorrencia=ocorrencia_ref.data_ocorrencia,
                desfeito_por_id=id_user,
                motivo=f"Transferência de Centro de Custo para {cc_destino.codigo_cc} - {cc_destino.nome}",
                dados_analise_anterior=None,
            ))

        if atualizar_cadastro_colab and colab_ref:
            colab_ref.centro_custo_id = novo_cc_id

        db.commit()

        extra_msg = (
            f" ({analises_desfeitas} análise(s) desfeita(s) e retornada(s) para Pendente)"
            if analises_desfeitas > 0
            else ""
        )
        return jsonify({
            'sucesso': True,
            'mensagem': f'{len(faltas_colaborador)} ocorrência(s) transferida(s) para {cc_destino.codigo_cc} - {cc_destino.nome}!{extra_msg}'
        }), 200

    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao mover Centro de Custo: {str(e)}'}), 500


@api_bp.route('/faltas/<int:ocorrencia_id>/devolver-cc', methods=['POST'])
def devolver_centro_custo_ocorrencia(ocorrencia_id):
    """Devolve o colaborador movimentado ao Centro de Custo de origem e desfaz todas as análises vinculadas a ele."""
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    try:
        ocorrencia_ref = (
            db.query(OcorrenciaFalta)
            .filter(OcorrenciaFalta.id == ocorrencia_id)
            .with_for_update()
            .first()
        )
        if not ocorrencia_ref:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Ocorrência não encontrada.'}), 404

        ultima_transf = (
            db.query(
                HistoricoAnaliseDesfeita.centro_custo_id,
                CentroCusto.codigo_cc,
                CentroCusto.nome.label('cc_nome'),
            )
            .join(CentroCusto, HistoricoAnaliseDesfeita.centro_custo_id == CentroCusto.id)
            .filter(
                HistoricoAnaliseDesfeita.colaborador_id == ocorrencia_ref.colaborador_id,
                HistoricoAnaliseDesfeita.motivo.ilike("Transferência de Centro de Custo%"),
            )
            .order_by(HistoricoAnaliseDesfeita.desfeito_em.desc())
            .first()
        )

        if not ultima_transf:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Não foi encontrado um setor de origem registrado para devolução.'}), 400

        cc_origem_id = ultima_transf.centro_custo_id
        if cc_origem_id == ocorrencia_ref.centro_custo_id:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'O colaborador já se encontra no Centro de Custo de origem.'}), 400

        faltas_colaborador = (
            db.query(OcorrenciaFalta)
            .filter(OcorrenciaFalta.colaborador_id == ocorrencia_ref.colaborador_id)
            .with_for_update()
            .all()
        )

        analises_desfeitas = 0
        for falta in faltas_colaborador:
            snapshot = None
            if falta.status == 'ANALISADA':
                analise_atual = db.query(AnaliseFalta).filter(AnaliseFalta.ocorrencia_id == falta.id).first()
                if analise_atual:
                    snapshot = json.dumps({
                        'ausencia_programada': analise_atual.ausencia_programada,
                        'comunicada_2h_antecedencia': analise_atual.comunicada_2h_antecedencia,
                        'autorizado_hora_extra': analise_atual.autorizado_hora_extra,
                        'autorizador_he_nome': analise_atual.autorizador_he_nome,
                        'conseguiu_he_cobertura': analise_atual.conseguiu_he_cobertura,
                        'cobridor_colaborador_id': analise_atual.cobridor_colaborador_id,
                        'redividiu_equipe': analise_atual.redividiu_equipe,
                        'qtd_pacientes': analise_atual.qtd_pacientes,
                        'qtd_colaboradores': analise_atual.qtd_colaboradores,
                        'justificativa_nao_redimensionada': analise_atual.justificativa_nao_redimensionada,
                    }, default=str)

                db.query(AnaliseFalta).filter(AnaliseFalta.ocorrencia_id == falta.id).delete(synchronize_session=False)
                falta.status = 'PENDENTE'
                analises_desfeitas += 1

            db.add(HistoricoAnaliseDesfeita(
                ocorrencia_id=falta.id,
                colaborador_id=falta.colaborador_id,
                centro_custo_id=falta.centro_custo_id,
                data_ocorrencia=falta.data_ocorrencia,
                desfeito_por_id=id_user,
                motivo=f"Devolução de Centro de Custo para {ultima_transf.codigo_cc} - {ultima_transf.cc_nome}",
                dados_analise_anterior=snapshot,
            ))
            falta.centro_custo_id = cc_origem_id

        colab_ref = db.query(Colaborador).filter(Colaborador.id == ocorrencia_ref.colaborador_id).first()
        if colab_ref:
            colab_ref.centro_custo_id = cc_origem_id

        db.commit()

        extra_msg = f" e {analises_desfeitas} análise(s) desfeita(s)" if analises_desfeitas > 0 else ""
        return jsonify({
            'sucesso': True,
            'mensagem': f'Colaborador devolvido para {ultima_transf.codigo_cc} - {ultima_transf.cc_nome} ({len(faltas_colaborador)} ocorrência(s) restaurada(s){extra_msg})!'
        }), 200

    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao devolver Centro de Custo: {str(e)}'}), 500


@api_bp.route('/faltas', methods=['GET'])
def listar_faltas():
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    status_filtro = str(request.args.get('status', 'PENDENTE')).strip().upper()
    if status_filtro not in ('PENDENTE', 'ANALISADA'):
        status_filtro = 'PENDENTE'

    cc_ids = None
    if not usuario_tem_escopo_global():
        cc_ids = _obter_ccs_usuario(db, id_user)
        if not cc_ids:
            return jsonify({
                'sucesso': True,
                'usuario_id': id_user,
                'faltas': [],
                'kpis_gestor': {'pendentes': 0, 'analisadas': 0}
            }), 200

    kpi_q = db.query(OcorrenciaFalta.status, func.count(OcorrenciaFalta.id))
    if cc_ids is not None:
        kpi_q = kpi_q.filter(OcorrenciaFalta.centro_custo_id.in_(cc_ids))
    kpi_map = dict(kpi_q.group_by(OcorrenciaFalta.status).all())

    query = (
        db.query(
            OcorrenciaFalta.id,
            OcorrenciaFalta.colaborador_id,
            OcorrenciaFalta.centro_custo_id,
            OcorrenciaFalta.data_ocorrencia,
            OcorrenciaFalta.status,
            Colaborador.cracha,
            Colaborador.nome.label('colaborador_nome'),
            Colaborador.sexo,
            Cargo.titulo.label('cargo_titulo'),
            CentroCusto.codigo_cc,
            CentroCusto.nome.label('centro_custo_nome')
        )
        .join(Colaborador, OcorrenciaFalta.colaborador_id == Colaborador.id)
        .join(CentroCusto, OcorrenciaFalta.centro_custo_id == CentroCusto.id)
        .outerjoin(Cargo, Colaborador.cargo_id == Cargo.id)
        .filter(OcorrenciaFalta.status == status_filtro)
    )

    if cc_ids is not None:
        query = query.filter(OcorrenciaFalta.centro_custo_id.in_(cc_ids))

    rows = query.order_by(OcorrenciaFalta.data_ocorrencia.desc()).limit(300).all()

    analises_map = {}
    if status_filtro == 'ANALISADA' and rows:
        ocorr_ids = [r.id for r in rows]
        AvaliadorColab = aliased(Colaborador)
        CobridorColab = aliased(Colaborador)
        CobridorCC = aliased(CentroCusto)

        analises_rows = (
            db.query(
                AnaliseFalta.ocorrencia_id,
                AnaliseFalta.ausencia_programada,
                AnaliseFalta.comunicada_2h_antecedencia,
                AnaliseFalta.foi_troca_folga,
                AnaliseFalta.autorizado_hora_extra,
                AnaliseFalta.autorizador_he_nome,
                AnaliseFalta.conseguiu_he_cobertura,
                AnaliseFalta.redividiu_equipe,
                AnaliseFalta.qtd_pacientes,
                AnaliseFalta.qtd_colaboradores,
                AnaliseFalta.justificativa_nao_redimensionada,
                AnaliseFalta.respondido_em,
                AvaliadorColab.nome.label('avaliador_nome'),
                CobridorColab.cracha.label('cobridor_cracha'),
                CobridorColab.nome.label('cobridor_nome'),
                CobridorCC.codigo_cc.label('cobridor_codigo_cc'),
                CobridorCC.nome.label('cobridor_cc_nome')
            )
            .join(Usuario, AnaliseFalta.avaliador_id == Usuario.id)
            .join(AvaliadorColab, Usuario.colaborador_id == AvaliadorColab.id)
            .outerjoin(CobridorColab, AnaliseFalta.cobridor_colaborador_id == CobridorColab.id)
            .outerjoin(CobridorCC, AnaliseFalta.cobridor_centro_custo_id == CobridorCC.id)
            .filter(AnaliseFalta.ocorrencia_id.in_(ocorr_ids))
            .all()
        )
        for a in analises_rows:
            dt_resp = (a.respondido_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if a.respondido_em else ''
            analises_map[a.ocorrencia_id] = {
                'ausencia_programada': a.ausencia_programada,
                'comunicada_2h_antecedencia': a.comunicada_2h_antecedencia,
                'foi_troca_folga': a.foi_troca_folga,
                'autorizado_hora_extra': a.autorizado_hora_extra,
                'autorizador_he_nome': a.autorizador_he_nome,
                'conseguiu_he_cobertura': a.conseguiu_he_cobertura,
                'redividiu_equipe': a.redividiu_equipe,
                'qtd_pacientes': a.qtd_pacientes,
                'qtd_colaboradores': a.qtd_colaboradores,
                'justificativa_nao_redimensionada': a.justificativa_nao_redimensionada,
                'cobridor': (
                    f"{a.cobridor_cracha} - {a.cobridor_nome} ({a.cobridor_codigo_cc} - {a.cobridor_cc_nome})"
                    if a.cobridor_nome else None
                ),
                'avaliador': a.avaliador_nome,
                'respondido_em': dt_resp
            }

    colab_ids = {r.colaborador_id for r in rows}
    movimentados_map = _mapa_colaboradores_movimentados(db, colab_ids)

    lista = []
    for r in rows:
        mov_obj = movimentados_map.get(r.colaborador_id)
        foi_movimentado = bool(mov_obj and mov_obj['cc_origem_id'] != r.centro_custo_id)
        lista.append({
            'id': r.id,
            'colaborador_id': r.colaborador_id,
            'centro_custo_id': r.centro_custo_id,
            'cracha': r.cracha,
            'colaborador_nome': r.colaborador_nome,
            'sexo': r.sexo,
            'cargo': r.cargo_titulo or '---',
            'codigo_cc': r.codigo_cc,
            'centro_custo': r.centro_custo_nome,
            'data_ocorrencia': r.data_ocorrencia.strftime('%d/%m/%Y'),
            'status': r.status,
            'movimentado_cc': foi_movimentado,
            'movimentado_detalhe': mov_obj['detalhe'] if foi_movimentado else None,
            'cc_origem_nome': mov_obj['cc_origem_nome'] if foi_movimentado else None,
            'analise': analises_map.get(r.id)
        })

    return jsonify({
        'sucesso': True,
        'usuario_id': id_user,
        'faltas': lista,
        'kpis_gestor': {
            'pendentes': kpi_map.get('PENDENTE', 0),
            'analisadas': kpi_map.get('ANALISADA', 0)
        }
    }), 200


def _normalizar_nome_lista(texto: str) -> str:
    return unicodedata.normalize('NFC', str(texto or '')).strip()


@api_bp.route('/listas-autorizacao', methods=['GET'])
def obter_listas_autorizacao():
    """Retorna as listas atualizadas (Plantão Adm e GER/COORD/SUP do banco) para Análise de Faltas e Programação."""
    if not session.get('usuario_id'):
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    listas = _obter_listas_autorizacao_ativas(db)
    return jsonify({
        'sucesso': True,
        'PLANTAO_ADM': listas['PLANTAO_ADM'],
        'COORDENACAO': listas['COORDENACAO'],
    }), 200

@api_bp.route('/analisar-falta', methods=['POST'])
def analisar_falta():
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    data = request.json or {}
    ocorrencia_id = data.get('ocorrencia_id')
    if not ocorrencia_id:
        return jsonify({'sucesso': False, 'mensagem': 'ID da ocorrência não informado.'}), 400

    ausencia_programada = bool(data.get('ausencia_programada'))

    db = get_db()
    ocorrencia = (
        db.query(OcorrenciaFalta)
        .filter(OcorrenciaFalta.id == int(ocorrencia_id))
        .with_for_update()
        .first()
    )
    if not ocorrencia:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': 'Ocorrência não encontrada.'}), 404

    if not usuario_tem_escopo_global():
        tem_acesso = (
            db.query(UsuarioCentroCusto.usuario_id)
            .filter(
                UsuarioCentroCusto.usuario_id == id_user,
                UsuarioCentroCusto.centro_custo_id == ocorrencia.centro_custo_id
            )
            .first()
        )
        if not tem_acesso:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Sem permissão para analisar este Centro de Custo.'}), 403

    if ocorrencia.status == 'ANALISADA':
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': 'Esta ocorrência já foi analisada.'}), 409

    if ausencia_programada:
        nova_analise = AnaliseFalta(
            ocorrencia_id=ocorrencia.id,
            avaliador_id=id_user,
            ausencia_programada=True,
            comunicada_2h_antecedencia=None,
            foi_troca_folga=None,
            autorizado_hora_extra=None,
            autorizador_he_nome=None,
            conseguiu_he_cobertura=None,
            cobridor_colaborador_id=None,
            cobridor_centro_custo_id=None,
            redividiu_equipe=None,
            qtd_pacientes=None,
            qtd_colaboradores=None,
            justificativa_nao_redimensionada=None
        )
        ocorrencia.status = 'ANALISADA'
        db.add(nova_analise)
        db.commit()
        return jsonify({'sucesso': True, 'mensagem': 'Ausência programada registrada com sucesso!'}), 200

    comunicada_2h = bool(data.get('comunicada_2h_antecedencia'))
    autorizado_he = bool(data.get('autorizado_hora_extra'))
    tipo_autorizador_he = str(data.get('tipo_autorizador_he') or '').strip().upper() or None
    autorizador_he_nome = str(data.get('autorizador_he_nome') or '').strip() or None
    conseguiu_he = bool(data.get('conseguiu_he_cobertura')) if autorizado_he else False
    cobridor_id_raw = data.get('cobridor_colaborador_id')

    if autorizado_he:
        autorizador_he_norm = _normalizar_nome_lista(autorizador_he_nome)
        listas_db = _obter_listas_autorizacao_ativas(db)
        permitidos_norm = {
            _normalizar_nome_lista(nome).upper(): nome
            for nome in (set(listas_db['PLANTAO_ADM']) | set(listas_db['COORDENACAO']))
        }
        chave_busca = autorizador_he_norm.upper()
        if not chave_busca or chave_busca not in permitidos_norm:
            db.rollback()
            return jsonify({
                'sucesso': False,
                'mensagem': f'Responsável inválido ({autorizador_he_norm or "vazio"}). Volte à Etapa 3 e selecione um nome.'
            }), 400

        nome_canonico = permitidos_norm[chave_busca]
        if tipo_autorizador_he == 'PLANTAO_ADM':
            autorizador_he_nome_salvo = f"[Plantão Adm] {nome_canonico}"
        elif tipo_autorizador_he == 'COORDENACAO':
            autorizador_he_nome_salvo = f"[GER/COORD/SUP] {nome_canonico}"
        else:
            autorizador_he_nome_salvo = nome_canonico
    else:
        autorizador_he_nome_salvo = None

    cobridor_id = None
    cobridor_cc_id = None
    redividiu = None
    qtd_pacientes = None
    qtd_colaboradores = None
    justificativa_texto = None

    if autorizado_he and conseguiu_he:
        if not cobridor_id_raw:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Informe o crachá/nome de quem cobriu a ausência.'}), 400

        cobridor_row = (
            db.query(Colaborador.id, Colaborador.cracha, Colaborador.nome, Colaborador.centro_custo_id)
            .filter(Colaborador.id == int(cobridor_id_raw), Colaborador.ativo.is_(True))
            .with_for_update()
            .first()
        )
        if not cobridor_row:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Colaborador selecionado para cobertura não encontrado.'}), 400

        if cobridor_row.id == ocorrencia.colaborador_id:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'O colaborador faltante não pode cobrir a própria falta.'}), 400

        FaltanteExistente = aliased(Colaborador)
        conflito = (
            db.query(
                AnaliseFalta.id,
                FaltanteExistente.nome.label('faltante_nome'),
                CentroCusto.nome.label('setor_nome')
            )
            .join(OcorrenciaFalta, AnaliseFalta.ocorrencia_id == OcorrenciaFalta.id)
            .join(FaltanteExistente, OcorrenciaFalta.colaborador_id == FaltanteExistente.id)
            .join(CentroCusto, OcorrenciaFalta.centro_custo_id == CentroCusto.id)
            .filter(
                AnaliseFalta.cobridor_colaborador_id == cobridor_row.id,
                OcorrenciaFalta.data_ocorrencia == ocorrencia.data_ocorrencia,
                OcorrenciaFalta.id != ocorrencia.id
            )
            .first()
        )
        if conflito:
            db.rollback()
            data_fmt = ocorrencia.data_ocorrencia.strftime('%d/%m/%Y')
            return jsonify({
                'sucesso': False,
                'mensagem': (
                    f'Conflito de escala: {cobridor_row.nome} (Crachá {cobridor_row.cracha}) já está cobrindo '
                    f'{conflito.faltante_nome} no setor {conflito.setor_nome} em {data_fmt}.'
                )
            }), 409

        cobridor_id = cobridor_row.id
        cobridor_cc_id = cobridor_row.centro_custo_id
        redividiu = False

    else:
        if data.get('redividiu_equipe') is None:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Informe a adequação da equipe.'}), 400

        redividiu = bool(data.get('redividiu_equipe'))

        if redividiu:
            try:
                qtd_pacientes = int(data.get('qtd_pacientes'))
                qtd_colaboradores = int(data.get('qtd_colaboradores'))
            except (TypeError, ValueError):
                db.rollback()
                return jsonify({
                    'sucesso': False,
                    'mensagem': 'Informe o número de pacientes e o número de colaboradores.'
                }), 400

            if qtd_pacientes < 1 or qtd_colaboradores < 1:
                db.rollback()
                return jsonify({
                    'sucesso': False,
                    'mensagem': 'O número de pacientes e de colaboradores devem ser maiores que zero.'
                }), 400
        else:
            remanejamentos_setores = data.get('remanejamentos_setores') or []
            itens_validos = []

            for item in remanejamentos_setores:
                try:
                    cc_id_item = int(item.get('cc_id') or 0)
                    qtd_item = int(item.get('qtd') or 0)
                except (TypeError, ValueError):
                    continue
                if cc_id_item > 0 and qtd_item > 0:
                    itens_validos.append((cc_id_item, qtd_item))

            if itens_validos:
                cc_ids_req = [cc_id for cc_id, _ in itens_validos]
                ccs_db = {
                    row.id: f"{row.codigo_cc} - {row.nome}"
                    for row in db.query(CentroCusto.id, CentroCusto.codigo_cc, CentroCusto.nome)
                    .filter(CentroCusto.id.in_(cc_ids_req), CentroCusto.ativo.is_(True))
                    .all()
                }
                if len(ccs_db) != len(set(cc_ids_req)):
                    db.rollback()
                    return jsonify({'sucesso': False, 'mensagem': 'Um ou mais Centros de Custo informados são inválidos.'}), 400

                qtd_colaboradores = sum(qtd for _, qtd in itens_validos)
                cobridor_cc_id = itens_validos[0][0]
                partes_desc = [f"{qtd} colab. de {ccs_db[cc_id]}" for cc_id, qtd in itens_validos]
                justificativa_texto = f"Remanejamento entre setores ({qtd_colaboradores} colab.): {'; '.join(partes_desc)}"
            else:
                try:
                    qtd_colaboradores = int(data.get('qtd_colaboradores') or 0)
                except (TypeError, ValueError):
                    qtd_colaboradores = 0

                cc_origem_rem_id = data.get('cc_origem_remanejamento_id')
                justificativa_texto = str(data.get('justificativa_nao_redimensionada') or '').strip()

                if qtd_colaboradores < 1 or not cc_origem_rem_id or not justificativa_texto:
                    db.rollback()
                    return jsonify({
                        'sucesso': False,
                        'mensagem': 'Adicione pelo menos um Centro de Custo de origem e a quantidade de colaboradores.'
                    }), 400

                cc_origem_existe = (
                    db.query(CentroCusto.id)
                    .filter(CentroCusto.id == int(cc_origem_rem_id), CentroCusto.ativo.is_(True))
                    .first()
                )
                if not cc_origem_existe:
                    db.rollback()
                    return jsonify({'sucesso': False, 'mensagem': 'Centro de Custo de origem inválido.'}), 400

                cobridor_cc_id = int(cc_origem_rem_id)

    nova_analise = AnaliseFalta(
        ocorrencia_id=ocorrencia.id,
        avaliador_id=id_user,
        ausencia_programada=False,
        comunicada_2h_antecedencia=comunicada_2h,
        foi_troca_folga=False,
        autorizado_hora_extra=autorizado_he,
        autorizador_he_nome=autorizador_he_nome_salvo,
        conseguiu_he_cobertura=conseguiu_he,
        cobridor_colaborador_id=cobridor_id,
        cobridor_centro_custo_id=cobridor_cc_id,
        redividiu_equipe=redividiu,
        qtd_pacientes=qtd_pacientes,
        qtd_colaboradores=qtd_colaboradores,
        justificativa_nao_redimensionada=justificativa_texto
    )
    ocorrencia.status = 'ANALISADA'
    db.add(nova_analise)
    db.commit()

    return jsonify({'sucesso': True, 'mensagem': 'Análise registrada com sucesso!'}), 200

# ==============================================================================
# ADMINISTRAÇÃO ROOT (VALIDAÇÃO CRACHÁ, CONVITES, GESTORES, ETL E MÉTRICAS)
# ==============================================================================
@api_bp.route('/colaboradores/<string:cracha>', methods=['GET'])
@requer_permissao('convites_acesso')
def validar_cracha_colaborador(cracha):

    cracha_limpo = str(cracha).strip()
    if not cracha_limpo:
        return jsonify({'sucesso': False, 'mensagem': 'Informe o crachá.'}), 400

    db = get_db()
    row = (
        db.query(
            Colaborador.id,
            Colaborador.cracha,
            Colaborador.nome,
            Colaborador.email,
            CentroCusto.nome.label('setor_atual')
        )
        .join(CentroCusto, Colaborador.centro_custo_id == CentroCusto.id)
        .filter(Colaborador.cracha == cracha_limpo, Colaborador.ativo.is_(True))
        .first()
    )

    if not row:
        return jsonify({
            'sucesso': False,
            'mensagem': f'Crachá "{cracha_limpo}" não encontrado ou colaborador inativo.'
        }), 404

    usuario_existente = (
        db.query(Usuario.id, Usuario.role, Usuario.ativo)
        .filter(Usuario.colaborador_id == row.id)
        .first()
    )
    if usuario_existente:
        status_txt = "ATIVO" if usuario_existente.ativo else "BLOQUEADO"
        return jsonify({
            'sucesso': False,
            'usuario_existente': True,
            'mensagem': (
                f'O crachá {cracha_limpo} ({row.nome}) já possui acesso liberado '
                f'(Perfil: {usuario_existente.role} • {status_txt}). '
                f'Para alterar setores ou senha, utilize a aba Gestão de Perfis.'
            )
        }), 409

    _expirar_convites_vencidos(db, row.id)
    db.commit()

    convite_ativo = (
        db.query(ConviteAcesso.id)
        .filter(
            ConviteAcesso.colaborador_id == row.id,
            ConviteAcesso.status == 'DISPONIVEL'
        )
        .first()
    )

    if convite_ativo:
        return jsonify({
            'sucesso': False,
            'convite_duplicado': True,
            'mensagem': f'Já existe uma hash DISPONÍVEL para o crachá {cracha_limpo} ({row.nome}). Reenvie ou remova a atual no Histórico.'
        }), 409

    return jsonify({
        'sucesso': True,
        'colaborador': {
            'id': row.id,
            'cracha': row.cracha,
            'nome': row.nome,
            'email': row.email or '',
            'setor_atual': row.setor_atual
        }
    }), 200


@api_bp.route('/visao-global/gestores', methods=['GET'])
@requer_permissao('faltas_visao_global', 'faltas_analisar')
def visao_global_gestores():
    db = get_db()

    usuarios = (
        db.query(Usuario)
        .options(
            joinedload(Usuario.colaborador).load_only(Colaborador.cracha, Colaborador.nome),
            selectinload(Usuario.centros_custo)
            .joinedload(UsuarioCentroCusto.centro_custo)
            .load_only(CentroCusto.id, CentroCusto.codigo_cc, CentroCusto.nome)
        )
        .filter(Usuario.role == 'GESTOR', Usuario.ativo.is_(True))
        .order_by(Usuario.id.asc())
        .all()
    )

    todos_cc_ids = list({
        uc.centro_custo_id
        for u in usuarios
        for uc in u.centros_custo
    })

    ocorrencias_por_cc = {cc_id: [] for cc_id in todos_cc_ids}

    if todos_cc_ids:
        AvaliadorColab = aliased(Colaborador)
        CobridorColab = aliased(Colaborador)
        CobridorCC = aliased(CentroCusto)

        rows = (
            db.query(
                OcorrenciaFalta.id,
                OcorrenciaFalta.colaborador_id,
                OcorrenciaFalta.centro_custo_id,
                OcorrenciaFalta.data_ocorrencia,
                OcorrenciaFalta.status,
                Colaborador.cracha,
                Colaborador.nome.label('colaborador_nome'),
                Colaborador.sexo,
                Cargo.titulo.label('cargo_titulo'),
                CentroCusto.codigo_cc,
                CentroCusto.nome.label('centro_custo_nome'),
                AnaliseFalta.ausencia_programada,
                AnaliseFalta.comunicada_2h_antecedencia,
                AnaliseFalta.autorizado_hora_extra,
                AnaliseFalta.autorizador_he_nome,
                AnaliseFalta.conseguiu_he_cobertura,
                AnaliseFalta.redividiu_equipe,
                AnaliseFalta.qtd_pacientes,
                AnaliseFalta.qtd_colaboradores,
                AnaliseFalta.justificativa_nao_redimensionada,
                AnaliseFalta.respondido_em,
                AvaliadorColab.nome.label('avaliador_nome'),
                CobridorColab.cracha.label('cobridor_cracha'),
                CobridorColab.nome.label('cobridor_nome'),
                CobridorCC.codigo_cc.label('cobridor_codigo_cc'),
                CobridorCC.nome.label('cobridor_cc_nome')
            )
            .join(Colaborador, OcorrenciaFalta.colaborador_id == Colaborador.id)
            .join(CentroCusto, OcorrenciaFalta.centro_custo_id == CentroCusto.id)
            .outerjoin(Cargo, Colaborador.cargo_id == Cargo.id)
            .outerjoin(AnaliseFalta, AnaliseFalta.ocorrencia_id == OcorrenciaFalta.id)
            .outerjoin(Usuario, AnaliseFalta.avaliador_id == Usuario.id)
            .outerjoin(AvaliadorColab, Usuario.colaborador_id == AvaliadorColab.id)
            .outerjoin(CobridorColab, AnaliseFalta.cobridor_colaborador_id == CobridorColab.id)
            .outerjoin(CobridorCC, AnaliseFalta.cobridor_centro_custo_id == CobridorCC.id)
            .filter(OcorrenciaFalta.centro_custo_id.in_(todos_cc_ids))
            .order_by(OcorrenciaFalta.data_ocorrencia.desc(), OcorrenciaFalta.id.desc())
            .limit(500)
            .all()
        )

        colab_ids = {r.colaborador_id for r in rows}
        movimentados_map = _mapa_colaboradores_movimentados(db, colab_ids)

        for r in rows:
            analise_obj = None
            if r.status == 'ANALISADA' and r.avaliador_nome:
                dt_resp = (r.respondido_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if r.respondido_em else ''
                analise_obj = {
                    'ausencia_programada': r.ausencia_programada,
                    'comunicada_2h_antecedencia': r.comunicada_2h_antecedencia,
                    'autorizado_hora_extra': r.autorizado_hora_extra,
                    'autorizador_he_nome': r.autorizador_he_nome,
                    'conseguiu_he_cobertura': r.conseguiu_he_cobertura,
                    'redividiu_equipe': r.redividiu_equipe,
                    'qtd_pacientes': r.qtd_pacientes,
                    'qtd_colaboradores': r.qtd_colaboradores,
                    'justificativa_nao_redimensionada': r.justificativa_nao_redimensionada,
                    'cobridor': (
                        f"{r.cobridor_cracha} - {r.cobridor_nome} ({r.cobridor_codigo_cc} - {r.cobridor_cc_nome})"
                        if r.cobridor_nome else None
                    ),
                    'avaliador': r.avaliador_nome,
                    'respondido_em': dt_resp
                }

            mov_obj = movimentados_map.get(r.colaborador_id)
            foi_movimentado = bool(mov_obj and mov_obj['cc_origem_id'] != r.centro_custo_id)
            ocorrencias_por_cc.setdefault(r.centro_custo_id, []).append({
                'id': r.id,
                'colaborador_id': r.colaborador_id,
                'centro_custo_id': r.centro_custo_id,
                'cracha': r.cracha,
                'colaborador_nome': r.colaborador_nome,
                'sexo': r.sexo,
                'cargo': r.cargo_titulo or '---',
                'codigo_cc': r.codigo_cc,
                'centro_custo': r.centro_custo_nome,
                'data_ocorrencia': r.data_ocorrencia.strftime('%d/%m/%Y'),
                'status': r.status,
                'movimentado_cc': foi_movimentado,
                'movimentado_detalhe': mov_obj['detalhe'] if foi_movimentado else None,
                'cc_origem_nome': mov_obj['cc_origem_nome'] if foi_movimentado else None,
                'analise': analise_obj
            })

    gestores_payload = []
    for u in usuarios:
        cc_ids_u = [uc.centro_custo_id for uc in u.centros_custo]
        ccs_nomes_u = [f"{uc.centro_custo.codigo_cc} - {uc.centro_custo.nome}" for uc in u.centros_custo]

        vistas = set()
        ocorr_gestor = []
        for cc_id in cc_ids_u:
            for oc in ocorrencias_por_cc.get(cc_id, []):
                if oc['id'] not in vistas:
                    vistas.add(oc['id'])
                    ocorr_gestor.append(oc)

        qtd_analisadas = sum(1 for oc in ocorr_gestor if oc['status'] == 'ANALISADA')
        qtd_pendentes = sum(1 for oc in ocorr_gestor if oc['status'] == 'PENDENTE')

        gestores_payload.append({
            'id': u.id,
            'cracha': u.colaborador.cracha,
            'nome': u.colaborador.nome,
            'centros_custo': ccs_nomes_u,
            'analises_feitas': qtd_analisadas,
            'pendentes': qtd_pendentes,
            'ocorrencias': ocorr_gestor
        })

    return jsonify({
        'sucesso': True,
        'gestores': gestores_payload
    }), 200


@api_bp.route('/visao-global/gestores/<int:usuario_id>/historico', methods=['GET'])
def historico_movimentacoes_gestor(usuario_id):
    id_logado = session.get('usuario_id')
    if not id_logado:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    if not usuario_tem_escopo_global() and int(id_logado) != int(usuario_id):
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

    db = get_db()
    user = (
        db.query(Usuario)
        .options(
            joinedload(Usuario.colaborador).load_only(Colaborador.cracha, Colaborador.nome),
            selectinload(Usuario.centros_custo)
        )
        .filter(Usuario.id == usuario_id)
        .first()
    )
    if not user:
        return jsonify({'sucesso': False, 'mensagem': 'Perfil não encontrado.'}), 404

    ccs_gestor = [uc.centro_custo_id for uc in user.centros_custo]
    eventos = []

    AutorUser = aliased(Usuario)
    AutorColab = aliased(Colaborador)

    q_analises = (
        db.query(
            AnaliseFalta.id,
            AnaliseFalta.avaliador_id,
            AnaliseFalta.respondido_em,
            AnaliseFalta.ausencia_programada,
            AnaliseFalta.autorizado_hora_extra,
            AnaliseFalta.conseguiu_he_cobertura,
            AnaliseFalta.redividiu_equipe,
            OcorrenciaFalta.data_ocorrencia,
            Colaborador.cracha,
            Colaborador.nome.label('colab_nome'),
            CentroCusto.codigo_cc,
            CentroCusto.nome.label('cc_nome'),
            AutorUser.role.label('autor_role'),
            AutorColab.nome.label('autor_nome'),
        )
        .join(OcorrenciaFalta, AnaliseFalta.ocorrencia_id == OcorrenciaFalta.id)
        .join(Colaborador, OcorrenciaFalta.colaborador_id == Colaborador.id)
        .join(CentroCusto, OcorrenciaFalta.centro_custo_id == CentroCusto.id)
        .join(AutorUser, AnaliseFalta.avaliador_id == AutorUser.id)
        .join(AutorColab, AutorUser.colaborador_id == AutorColab.id)
    )
    if ccs_gestor:
        q_analises = q_analises.filter(
            or_(
                OcorrenciaFalta.centro_custo_id.in_(ccs_gestor),
                AnaliseFalta.avaliador_id == usuario_id,
            )
        )
    else:
        q_analises = q_analises.filter(AnaliseFalta.avaliador_id == usuario_id)

    for a in q_analises.order_by(AnaliseFalta.respondido_em.desc()).limit(200).all():
        if a.ausencia_programada:
            resumo = "Ausência programada"
        elif a.autorizado_hora_extra and a.conseguiu_he_cobertura:
            resumo = "Cobertura com Hora Extra"
        elif a.redividiu_equipe:
            resumo = "Equipe redimensionada"
        else:
            resumo = "Sem redimensionamento (justificado)"

        outro_perfil = int(a.avaliador_id) != int(usuario_id)
        eventos.append({
            'ts': a.respondido_em.isoformat() if a.respondido_em else '',
            'data_hora': (a.respondido_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if a.respondido_em else '--',
            'tipo': 'ANALISE',
            'tipo_label': 'Análise Registrada',
            'colaborador': f"{a.cracha} - {a.colab_nome}",
            'data_falta': a.data_ocorrencia.strftime('%d/%m/%Y') if a.data_ocorrencia else '--',
            'setor': f"{a.codigo_cc} - {a.cc_nome}",
            'detalhe': resumo,
            'executado_por': f"{a.autor_nome} ({a.autor_role})",
            'outro_perfil': outro_perfil,
        })

    q_hist = (
        db.query(
            HistoricoAnaliseDesfeita.id,
            HistoricoAnaliseDesfeita.desfeito_por_id,
            HistoricoAnaliseDesfeita.desfeito_em,
            HistoricoAnaliseDesfeita.data_ocorrencia,
            HistoricoAnaliseDesfeita.motivo,
            Colaborador.cracha,
            Colaborador.nome.label('colab_nome'),
            CentroCusto.codigo_cc,
            CentroCusto.nome.label('cc_nome'),
            AutorUser.role.label('autor_role'),
            AutorColab.nome.label('autor_nome'),
        )
        .join(Colaborador, HistoricoAnaliseDesfeita.colaborador_id == Colaborador.id)
        .join(CentroCusto, HistoricoAnaliseDesfeita.centro_custo_id == CentroCusto.id)
        .join(AutorUser, HistoricoAnaliseDesfeita.desfeito_por_id == AutorUser.id)
        .join(AutorColab, AutorUser.colaborador_id == AutorColab.id)
    )
    if ccs_gestor:
        q_hist = q_hist.filter(
            or_(
                HistoricoAnaliseDesfeita.centro_custo_id.in_(ccs_gestor),
                HistoricoAnaliseDesfeita.desfeito_por_id == usuario_id,
            )
        )
    else:
        q_hist = q_hist.filter(HistoricoAnaliseDesfeita.desfeito_por_id == usuario_id)

    for d in q_hist.order_by(HistoricoAnaliseDesfeita.desfeito_em.desc()).limit(200).all():
        motivo_txt = d.motivo or ''
        if motivo_txt.startswith('Transferência de Centro de Custo'):
            tipo_cod = 'TRANSFERENCIA'
            tipo_lbl = 'Transferência de Setor'
        elif motivo_txt.startswith('Devolução de Centro de Custo'):
            tipo_cod = 'DEVOLUCAO'
            tipo_lbl = 'Devolução de Setor'
        else:
            tipo_cod = 'DESFEITA'
            tipo_lbl = 'Análise Desfeita'

        outro_perfil = int(d.desfeito_por_id) != int(usuario_id)
        eventos.append({
            'ts': d.desfeito_em.isoformat() if d.desfeito_em else '',
            'data_hora': (d.desfeito_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if d.desfeito_em else '--',
            'tipo': tipo_cod,
            'tipo_label': tipo_lbl,
            'colaborador': f"{d.cracha} - {d.colab_nome}",
            'data_falta': d.data_ocorrencia.strftime('%d/%m/%Y') if d.data_ocorrencia else '--',
            'setor': f"{d.codigo_cc} - {d.cc_nome}",
            'detalhe': motivo_txt or '--',
            'executado_por': f"{d.autor_nome} ({d.autor_role})",
            'outro_perfil': outro_perfil,
        })

    eventos.sort(key=lambda x: x['ts'], reverse=True)

    return jsonify({
        'sucesso': True,
        'gestor': {
            'id': user.id,
            'cracha': user.colaborador.cracha,
            'nome': user.colaborador.nome,
        },
        'movimentacoes': eventos
    }), 200


@api_bp.route('/faltas/<int:ocorrencia_id>/desfazer-analise', methods=['POST'])
def desfazer_analise_falta(ocorrencia_id):
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    data = request.json or {}
    motivo = str(data.get('motivo') or '').strip()
    if not motivo:
        return jsonify({'sucesso': False, 'mensagem': 'Informe o motivo para desfazer a análise.'}), 400

    db = get_db()
    ocorrencia = (
        db.query(OcorrenciaFalta)
        .filter(OcorrenciaFalta.id == int(ocorrencia_id))
        .with_for_update()
        .first()
    )
    if not ocorrencia:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': 'Ocorrência não encontrada.'}), 404

    if not usuario_tem_escopo_global():
        tem_acesso = (
            db.query(UsuarioCentroCusto.usuario_id)
            .filter(
                UsuarioCentroCusto.usuario_id == id_user,
                UsuarioCentroCusto.centro_custo_id == ocorrencia.centro_custo_id
            )
            .first()
        )
        if not tem_acesso:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Sem permissão para este Centro de Custo.'}), 403

    if ocorrencia.status != 'ANALISADA':
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': 'Esta ocorrência não está analisada.'}), 400

    analise_atual = db.query(AnaliseFalta).filter(AnaliseFalta.ocorrencia_id == ocorrencia.id).first()
    snapshot = None
    if analise_atual:
        snapshot = json.dumps({
            'ausencia_programada': analise_atual.ausencia_programada,
            'comunicada_2h_antecedencia': analise_atual.comunicada_2h_antecedencia,
            'autorizado_hora_extra': analise_atual.autorizado_hora_extra,
            'autorizador_he_nome': analise_atual.autorizador_he_nome,
            'conseguiu_he_cobertura': analise_atual.conseguiu_he_cobertura,
            'cobridor_colaborador_id': analise_atual.cobridor_colaborador_id,
            'redividiu_equipe': analise_atual.redividiu_equipe,
            'qtd_pacientes': analise_atual.qtd_pacientes,
            'qtd_colaboradores': analise_atual.qtd_colaboradores,
            'justificativa_nao_redimensionada': analise_atual.justificativa_nao_redimensionada,
        }, default=str)

    registro_hist = HistoricoAnaliseDesfeita(
        ocorrencia_id=ocorrencia.id,
        colaborador_id=ocorrencia.colaborador_id,
        centro_custo_id=ocorrencia.centro_custo_id,
        data_ocorrencia=ocorrencia.data_ocorrencia,
        desfeito_por_id=id_user,
        motivo=motivo,
        dados_analise_anterior=snapshot,
    )
    db.add(registro_hist)

    db.query(AnaliseFalta).filter(AnaliseFalta.ocorrencia_id == ocorrencia.id).delete(synchronize_session=False)
    ocorrencia.status = 'PENDENTE'
    db.commit()

    return jsonify({'sucesso': True, 'mensagem': 'Análise desfeita e motivo salvo no histórico!'}), 200


@api_bp.route('/centros-custo', methods=['GET'])
@requer_permissao('convites_acesso', 'gestao_perfis')
def listar_centros_custo():

    db = get_db()
    ccs = (
        db.query(CentroCusto.id, CentroCusto.codigo_cc, CentroCusto.nome)
        .filter(CentroCusto.ativo.is_(True))
        .order_by(CentroCusto.nome.asc())
        .all()
    )
    return jsonify({
        'sucesso': True,
        'centros_custo': [{'id': c.id, 'codigo_cc': c.codigo_cc, 'nome': c.nome} for c in ccs]
    }), 200


@api_bp.route('/convites', methods=['GET', 'POST'])
@requer_permissao('convites_acesso')
def convites_api():
    db = get_db()
    perfis_sys = garantir_perfis_sistema(db)

    if request.method == 'POST':
        data = request.json or {}
        cracha = str(data.get('cracha', '')).strip()
        email_destino = str(data.get('email_destino', '')).strip().lower()
        ccs_ids = data.get('centros_custo_ids', [])
        dias_validade = int(data.get('dias_validade', 7))
        perfil_id_raw = data.get('perfil_id')

        if not cracha:
            return jsonify({'sucesso': False, 'mensagem': 'Informe o crachá do colaborador.'}), 400

        if not email_destino or '@' not in email_destino:
            return jsonify({'sucesso': False, 'mensagem': 'Informe um e-mail de destino válido.'}), 400

        perfil_escolhido = None
        if perfil_id_raw:
            perfil_escolhido = db.query(PerfilAcesso).filter(
                PerfilAcesso.id == int(perfil_id_raw),
                PerfilAcesso.ativo.is_(True),
            ).first()
        if not perfil_escolhido:
            perfil_escolhido = perfis_sys['GESTOR']

        colab = (
            db.query(Colaborador.id, Colaborador.nome)
            .filter(Colaborador.cracha == cracha, Colaborador.ativo.is_(True))
            .first()
        )
        if not colab:
            return jsonify({'sucesso': False, 'mensagem': f'Crachá {cracha} não encontrado ou inativo.'}), 404

        usuario_existente = (
            db.query(Usuario.id, Usuario.role, Usuario.ativo)
            .filter(Usuario.colaborador_id == colab.id)
            .first()
        )
        if usuario_existente:
            status_txt = "ATIVO" if usuario_existente.ativo else "BLOQUEADO"
            return jsonify({
                'sucesso': False,
                'mensagem': (
                    f'O crachá {cracha} ({colab.nome}) já possui acesso liberado ({status_txt}). '
                    f'Gerencie o perfil na aba Gestão de Perfis.'
                )
            }), 409

        if not perfil_escolhido.escopo_global and not perfil_escolhido.is_superadmin and not ccs_ids:
            return jsonify({'sucesso': False, 'mensagem': 'Selecione ao menos um Centro de Custo para este perfil.'}), 400

        _expirar_convites_vencidos(db, colab.id)
        ja_existe = (
            db.query(ConviteAcesso.id)
            .filter(
                ConviteAcesso.colaborador_id == colab.id,
                ConviteAcesso.status == 'DISPONIVEL'
            )
            .first()
        )
        if ja_existe:
            return jsonify({
                'sucesso': False,
                'mensagem': f'O crachá {cracha} ({colab.nome}) já possui uma hash DISPONÍVEL. Use Reenviar ou Remover no Histórico.'
            }), 409

        codigo_plain = secrets.token_hex(4).upper()
        codigo_hash = hashlib.sha256(codigo_plain.encode('utf-8')).hexdigest()

        novo_convite = ConviteAcesso(
            codigo_hash=codigo_hash,
            colaborador_id=colab.id,
            email_destino=email_destino,
            perfil_id=perfil_escolhido.id,
            status='DISPONIVEL',
            expira_em=datetime.now(timezone.utc) + timedelta(days=dias_validade),
            criado_por_id=session['usuario_id']
        )
        db.add(novo_convite)
        db.flush()

        cc_ids_unicos = [int(cc_id) for cc_id in set(ccs_ids)]
        nomes_ccs = (
            [row[0] for row in db.query(CentroCusto.nome).filter(CentroCusto.id.in_(cc_ids_unicos)).all()]
            if cc_ids_unicos
            else [f"Perfil: {perfil_escolhido.nome} (Acesso Global)"]
        )

        if cc_ids_unicos:
            db.bulk_save_objects([
                ConviteCentroCusto(convite_id=novo_convite.id, centro_custo_id=cc_id)
                for cc_id in cc_ids_unicos
            ])

        base_url = request.host_url.rstrip('/')
        link_primeiro_acesso = f"{base_url}/primeiro-acesso?codigo={codigo_plain}"

        notificador = NotificadorEmail()
        enviado_ok, erro_envio = notificador.enviar_convite_primeiro_acesso(
            destinatario=email_destino,
            nome_gestor=colab.nome,
            cracha=cracha,
            codigo_hash=codigo_plain,
            link_acesso=link_primeiro_acesso,
            dias_validade=dias_validade,
            centros_custo=nomes_ccs,
        )

        db.add(LogEnvioEmail(
            convite_id=novo_convite.id,
            destinatario=email_destino,
            status_envio='ENVIADO' if enviado_ok else 'ERRO',
            detalhe_erro=erro_envio,
        ))

        db.commit()

        msg_retorno = (
            f'Convite ({perfil_escolhido.nome}) gerado e enviado para {email_destino}!'
            if enviado_ok
            else f'Hash gerada, mas falha no e-mail: {erro_envio}'
        )

        return jsonify({
            'sucesso': True,
            'email_enviado': enviado_ok,
            'erro_envio': erro_envio,
            'mensagem': msg_retorno,
            'codigo_ativacao': codigo_plain,
            'link_acesso': link_primeiro_acesso,
            'colaborador': colab.nome,
            'perfil_nome': perfil_escolhido.nome,
        }), 201

    _expirar_convites_vencidos(db)
    db.commit()

    convites = (
        db.query(ConviteAcesso)
        .options(
            joinedload(ConviteAcesso.colaborador).load_only(Colaborador.cracha, Colaborador.nome),
            joinedload(ConviteAcesso.perfil_acesso).load_only(PerfilAcesso.nome),
            selectinload(ConviteAcesso.centros_custo)
            .joinedload(ConviteCentroCusto.centro_custo)
            .load_only(CentroCusto.nome)
        )
        .order_by(ConviteAcesso.criado_em.desc())
        .limit(80)
        .all()
    )

    lista = [
        {
            'id': c.id,
            'cracha': c.colaborador.cracha,
            'colaborador': c.colaborador.nome,
            'email_destino': c.email_destino,
            'perfil_nome': c.perfil_acesso.nome if c.perfil_acesso else 'Gestor Operacional',
            'status': c.status,
            'criado_em': (c.criado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M'),
            'expira_em': (c.expira_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M'),
            'centros_custo': [cc.centro_custo.nome for cc in c.centros_custo]
        }
        for c in convites
    ]

    return jsonify({'sucesso': True, 'convites': lista}), 200


@api_bp.route('/convites/<int:convite_id>/reenviar', methods=['POST'])
@requer_permissao('convites_acesso')
def reenviar_convite_api(convite_id):

    db = get_db()
    convite = (
        db.query(ConviteAcesso)
        .options(
            joinedload(ConviteAcesso.colaborador).load_only(Colaborador.cracha, Colaborador.nome),
            selectinload(ConviteAcesso.centros_custo)
            .joinedload(ConviteCentroCusto.centro_custo)
            .load_only(CentroCusto.nome)
        )
        .filter(ConviteAcesso.id == convite_id)
        .with_for_update(of=ConviteAcesso)
        .first()
    )

    if not convite:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': 'Convite não encontrado.'}), 404

    if convite.status != 'DISPONIVEL':
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Não é possível reenviar um convite com status {convite.status}.'}), 400

    novo_codigo_plain = secrets.token_hex(4).upper()
    convite.codigo_hash = hashlib.sha256(novo_codigo_plain.encode('utf-8')).hexdigest()
    convite.expira_em = datetime.now(timezone.utc) + timedelta(days=7)

    nomes_ccs = [cc.centro_custo.nome for cc in convite.centros_custo]
    base_url = request.host_url.rstrip('/')
    link_primeiro_acesso = f"{base_url}/primeiro-acesso?codigo={novo_codigo_plain}"

    notificador = NotificadorEmail()
    enviado_ok, erro_envio = notificador.enviar_convite_primeiro_acesso(
        destinatario=convite.email_destino,
        nome_gestor=convite.colaborador.nome,
        cracha=convite.colaborador.cracha,
        codigo_hash=novo_codigo_plain,
        link_acesso=link_primeiro_acesso,
        dias_validade=7,
        centros_custo=nomes_ccs,
    )

    db.add(LogEnvioEmail(
        convite_id=convite.id,
        destinatario=convite.email_destino,
        status_envio='ENVIADO' if enviado_ok else 'ERRO',
        detalhe_erro=erro_envio,
    ))

    db.commit()

    if enviado_ok:
        return jsonify({
            'sucesso': True,
            'mensagem': f'Nova hash ({novo_codigo_plain}) reenviada para {convite.email_destino}!',
            'codigo_ativacao': novo_codigo_plain
        }), 200
    else:
        return jsonify({
            'sucesso': False,
            'mensagem': f'Falha ao reenviar e-mail: {erro_envio}'
        }), 502


@api_bp.route('/convites/<int:convite_id>', methods=['DELETE'])
@requer_permissao('convites_acesso')
def remover_convite_api(convite_id):

    db = get_db()
    convite = db.query(ConviteAcesso).filter(ConviteAcesso.id == convite_id).with_for_update().first()

    if not convite:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': 'Convite não encontrado.'}), 404

    if convite.status == 'UTILIZADO':
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': 'Convites já utilizados não podem ser removidos.'}), 400

    db.delete(convite)
    db.commit()

    return jsonify({'sucesso': True, 'mensagem': 'Hash removida com sucesso! O crachá está liberado.'}), 200


# ==============================================================================
# GESTÃO DE PERFIS (GESTORES E ROOT)
# ==============================================================================

@api_bp.route('/gestores', methods=['GET'])
@requer_permissao('gestao_perfis')
def listar_gestores():
    db = get_db()
    garantir_perfis_sistema(db)

    usuarios = (
        db.query(Usuario)
        .options(
            joinedload(Usuario.colaborador).load_only(Colaborador.cracha, Colaborador.nome),
            joinedload(Usuario.perfil_acesso).selectinload(PerfilAcesso.permissoes),
            selectinload(Usuario.centros_custo)
            .joinedload(UsuarioCentroCusto.centro_custo)
            .load_only(CentroCusto.id, CentroCusto.codigo_cc, CentroCusto.nome)
        )
        .order_by(Usuario.role.desc(), Usuario.id.asc())
        .all()
    )

    perfis_disp = (
        db.query(PerfilAcesso)
        .options(selectinload(PerfilAcesso.permissoes))
        .filter(PerfilAcesso.ativo.is_(True))
        .order_by(PerfilAcesso.is_superadmin.desc(), PerfilAcesso.is_sistema.desc(), PerfilAcesso.nome.asc())
        .all()
    )

    return jsonify({
        'sucesso': True,
        'usuario_logado_id': session.get('usuario_id'),
        'perfis_disponiveis': [
            {
                'id': p.id,
                'codigo': p.codigo,
                'nome': p.nome,
                'descricao': p.descricao or '',
                'escopo_global': bool(p.escopo_global or p.is_superadmin),
                'is_superadmin': bool(p.is_superadmin),
                'is_sistema': bool(p.is_sistema),
                'qtd_permissoes': len(CODIGOS_PERMISSOES_VALIDOS) if p.is_superadmin else len(p.permissoes),
            }
            for p in perfis_disp
        ],
        'gestores': [
            {
                'id': u.id,
                'cracha': u.colaborador.cracha,
                'nome': u.colaborador.nome,
                'role': (u.role or 'GESTOR').upper(),
                'perfil_id': u.perfil_id,
                'perfil_nome': (
                    u.perfil_acesso.nome
                    if u.perfil_acesso
                    else ('Administrador (ROOT)' if (u.role or '').upper() == 'ROOT' else 'Gestor Operacional')
                ),
                'escopo_global': (
                    bool(u.perfil_acesso.escopo_global or u.perfil_acesso.is_superadmin)
                    if u.perfil_acesso
                    else ((u.role or '').upper() == 'ROOT')
                ),
                'is_superadmin': (
                    bool(u.perfil_acesso.is_superadmin)
                    if u.perfil_acesso
                    else ((u.role or '').upper() == 'ROOT')
                ),
                'ativo': u.ativo,
                'centros_custo': [f"{uc.centro_custo.codigo_cc} - {uc.centro_custo.nome}" for uc in u.centros_custo],
                'centros_custo_ids': [uc.centro_custo_id for uc in u.centros_custo]
            } for u in usuarios
        ]
    }), 200


@api_bp.route('/gestores/<int:usuario_id>/centros-custo', methods=['PUT'])
@requer_permissao('gestao_perfis')
def atualizar_ccs_gestor(usuario_id):
    data = request.json or {}
    novos_ids = {int(cc_id) for cc_id in data.get('centros_custo_ids', [])}

    db = get_db()
    user = (
        db.query(Usuario)
        .options(joinedload(Usuario.perfil_acesso))
        .filter(Usuario.id == usuario_id)
        .first()
    )
    if not user:
        return jsonify({'sucesso': False, 'mensagem': 'Usuário não encontrado.'}), 404

    eh_super = bool(user.perfil_acesso.is_superadmin) if user.perfil_acesso else ((user.role or '').upper() == 'ROOT')
    eh_global = bool(user.perfil_acesso.escopo_global) if user.perfil_acesso else eh_super

    if eh_super:
        return jsonify({'sucesso': False, 'mensagem': 'Administrador ROOT possui acesso global irrestrito.'}), 400

    if not eh_global and not novos_ids:
        return jsonify({'sucesso': False, 'mensagem': 'Selecione ao menos 1 Centro de Custo para este perfil.'}), 400

    db.query(UsuarioCentroCusto).filter(UsuarioCentroCusto.usuario_id == usuario_id).delete(synchronize_session=False)
    if novos_ids:
        db.bulk_save_objects([
            UsuarioCentroCusto(usuario_id=usuario_id, centro_custo_id=cc_id)
            for cc_id in novos_ids
        ])

    db.commit()
    return jsonify({'sucesso': True, 'mensagem': 'Centros de Custo atualizados com sucesso!'}), 200


@api_bp.route('/root/perfis-acesso', methods=['GET', 'POST'])
@requer_permissao('gestao_perfis', 'convites_acesso')
def gerenciar_perfis_acesso_api():
    db = get_db()
    garantir_perfis_sistema(db)

    if request.method == 'GET':
        perfis = (
            db.query(PerfilAcesso)
            .options(
                selectinload(PerfilAcesso.permissoes),
                selectinload(PerfilAcesso.usuarios),
            )
            .filter(PerfilAcesso.ativo.is_(True))
            .order_by(PerfilAcesso.is_superadmin.desc(), PerfilAcesso.is_sistema.desc(), PerfilAcesso.nome.asc())
            .all()
        )
        return jsonify({
            'sucesso': True,
            'catalogo_permissoes': CATALOGO_PERMISSOES,
            'perfis': [
                {
                    'id': p.id,
                    'codigo': p.codigo,
                    'nome': p.nome,
                    'descricao': p.descricao or '',
                    'escopo_global': bool(p.escopo_global or p.is_superadmin),
                    'is_superadmin': bool(p.is_superadmin),
                    'is_sistema': bool(p.is_sistema),
                    'qtd_usuarios': len([u for u in p.usuarios if u.ativo]),
                    'permissoes': (
                        sorted(list(CODIGOS_PERMISSOES_VALIDOS))
                        if p.is_superadmin
                        else sorted([pp.permissao_codigo for pp in p.permissoes])
                    ),
                }
                for p in perfis
            ],
        }), 200

    if not tem_permissao('gestao_perfis'):
        return jsonify({'sucesso': False, 'mensagem': 'Sem permissão para criar perfis.'}), 403

    data = request.json or {}
    nome = str(data.get('nome') or '').strip()[:100]
    descricao = str(data.get('descricao') or '').strip()[:255] or None
    escopo_global = bool(data.get('escopo_global'))
    permissoes_raw = data.get('permissoes') or []

    if len(nome) < 3:
        return jsonify({'sucesso': False, 'mensagem': 'Informe um nome para o perfil (mínimo 3 caracteres).'}), 400

    permissoes_validas = sorted({
        str(cod).strip()
        for cod in permissoes_raw
        if str(cod).strip() in CODIGOS_PERMISSOES_VALIDOS
    })
    if not permissoes_validas:
        return jsonify({'sucesso': False, 'mensagem': 'Marque pelo menos um botão/permissão para este perfil.'}), 400

    duplicado = (
        db.query(PerfilAcesso.id)
        .filter(func.lower(PerfilAcesso.nome) == nome.lower())
        .first()
    )
    if duplicado:
        return jsonify({'sucesso': False, 'mensagem': 'Já existe um perfil cadastrado com esse nome.'}), 409

    try:
        base_cod = gerar_codigo_perfil(nome)
        cod_final = base_cod
        sufixo = 2
        while db.query(PerfilAcesso.id).filter(PerfilAcesso.codigo == cod_final).first():
            cod_final = f"{base_cod[:50]}_{sufixo}"
            sufixo += 1

        agora = datetime.now(timezone.utc)
        novo_perfil = PerfilAcesso(
            codigo=cod_final,
            nome=nome,
            descricao=descricao,
            escopo_global=escopo_global,
            is_superadmin=False,
            is_sistema=False,
            ativo=True,
            criado_em=agora,
            atualizado_em=agora,
        )
        db.add(novo_perfil)
        db.flush()

        for cod in permissoes_validas:
            db.add(PerfilPermissao(perfil_id=novo_perfil.id, permissao_codigo=cod))

        db.commit()
        return jsonify({
            'sucesso': True,
            'mensagem': f'Perfil "{nome}" criado com {len(permissoes_validas)} permissão(ões)!',
            'perfil_id': novo_perfil.id,
        }), 201
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao criar perfil: {str(e)}'}), 500


@api_bp.route('/root/perfis-acesso/<int:perfil_id>', methods=['PUT', 'DELETE'])
def editar_ou_excluir_perfil_acesso_api(perfil_id):
    if not session.get('usuario_id'):
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    pode_gerenciar = (
        session.get('usuario_perfil') == 'ROOT'
        or usuario_tem_escopo_global()
        or tem_permissao('gestao_perfis')
    )
    if not pode_gerenciar:
        return jsonify({'sucesso': False, 'mensagem': 'Seu perfil não possui permissão para este recurso.'}), 403

    db = get_db()
    garantir_perfis_sistema(db)

    perfil_obj = (
        db.query(PerfilAcesso)
        .options(selectinload(PerfilAcesso.usuarios))
        .filter(PerfilAcesso.id == perfil_id)
        .first()
    )
    if not perfil_obj:
        return jsonify({'sucesso': False, 'mensagem': 'Perfil não encontrado.'}), 404

    if perfil_obj.is_superadmin:
        return jsonify({'sucesso': False, 'mensagem': 'O perfil Administrador (ROOT) possui acesso total protegido.'}), 400

    if request.method == 'DELETE':
        if perfil_obj.is_sistema:
            return jsonify({'sucesso': False, 'mensagem': 'Perfis padrão do sistema não podem ser excluídos.'}), 400
        qtd_vinc = len(perfil_obj.usuarios)
        if qtd_vinc > 0:
            return jsonify({
                'sucesso': False,
                'mensagem': f'Existem {qtd_vinc} usuário(s) vinculados a este perfil. Reatribua-os antes de excluir.'
            }), 400
        try:
            db.delete(perfil_obj)
            db.commit()
            return jsonify({'sucesso': True, 'mensagem': 'Perfil excluído com sucesso!'}), 200
        except Exception as e:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': f'Erro ao excluir perfil: {str(e)}'}), 500

    data = request.json or {}
    nome = str(data.get('nome') or '').strip()[:100]
    descricao = str(data.get('descricao') or '').strip()[:255] or None
    escopo_global = bool(data.get('escopo_global'))
    permissoes_raw = data.get('permissoes') or []

    if len(nome) < 3:
        return jsonify({'sucesso': False, 'mensagem': 'Informe um nome válido (mínimo 3 caracteres).'}), 400

    permissoes_validas = sorted({
        str(cod).strip()
        for cod in permissoes_raw
        if str(cod).strip() in CODIGOS_PERMISSOES_VALIDOS
    })
    if not permissoes_validas:
        return jsonify({'sucesso': False, 'mensagem': 'Marque pelo menos um botão/permissão.'}), 400

    duplicado = (
        db.query(PerfilAcesso.id)
        .filter(func.lower(PerfilAcesso.nome) == nome.lower(), PerfilAcesso.id != perfil_id)
        .first()
    )
    if duplicado:
        return jsonify({'sucesso': False, 'mensagem': 'Já existe outro perfil com esse nome.'}), 409

    try:
        if not perfil_obj.is_sistema:
            perfil_obj.nome = nome
        perfil_obj.descricao = descricao
        perfil_obj.escopo_global = escopo_global
        perfil_obj.atualizado_em = datetime.now(timezone.utc)

        db.query(PerfilPermissao).filter(PerfilPermissao.perfil_id == perfil_id).delete(synchronize_session=False)
        for cod in permissoes_validas:
            db.add(PerfilPermissao(perfil_id=perfil_id, permissao_codigo=cod))

        db.commit()
        return jsonify({
            'sucesso': True,
            'mensagem': f'Perfil "{perfil_obj.nome}" atualizado! As permissões já estão valendo para os usuários vinculados.',
        }), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao atualizar perfil: {str(e)}'}), 500


@api_bp.route('/gestores/<int:usuario_id>/privilegios', methods=['PUT'])
@requer_permissao('gestao_perfis')
def atualizar_privilegios_gestor(usuario_id):
    data = request.json or {}
    perfil_id_raw = data.get('perfil_id')
    novo_role = str(data.get('role', '')).strip().upper()

    db = get_db()
    perfis_sys = garantir_perfis_sistema(db)

    user = (
        db.query(Usuario)
        .options(joinedload(Usuario.perfil_acesso))
        .filter(Usuario.id == usuario_id)
        .first()
    )
    if not user:
        return jsonify({'sucesso': False, 'mensagem': 'Usuário não encontrado.'}), 404

    perfil_destino = None
    if perfil_id_raw not in (None, '', 0, '0'):
        perfil_destino = db.query(PerfilAcesso).filter(
            PerfilAcesso.id == int(perfil_id_raw),
            PerfilAcesso.ativo.is_(True),
        ).first()
    elif novo_role in ('ROOT', 'GESTOR'):
        perfil_destino = perfis_sys[novo_role]

    if not perfil_destino:
        return jsonify({'sucesso': False, 'mensagem': 'Selecione um perfil de acesso válido.'}), 400

    if usuario_id == session.get('usuario_id') and not perfil_destino.is_superadmin:
        return jsonify({'sucesso': False, 'mensagem': 'Você não pode remover seu próprio privilégio de Administrador ROOT.'}), 400

    era_super = bool(user.perfil_acesso.is_superadmin) if user.perfil_acesso else (user.role == 'ROOT')
    if era_super and not perfil_destino.is_superadmin:
        total_roots = (
            db.query(func.count(Usuario.id))
            .filter(Usuario.role == 'ROOT', Usuario.ativo.is_(True))
            .scalar() or 0
        )
        if total_roots <= 1:
            return jsonify({'sucesso': False, 'mensagem': 'O sistema deve manter ao menos 1 administrador ROOT ativo.'}), 400

    user.perfil_id = perfil_destino.id
    user.role = 'ROOT' if perfil_destino.is_superadmin else 'GESTOR'

    if perfil_destino.is_superadmin:
        db.query(UsuarioCentroCusto).filter(UsuarioCentroCusto.usuario_id == usuario_id).delete(synchronize_session=False)

    db.commit()
    return jsonify({
        'sucesso': True,
        'mensagem': f'Perfil atualizado para "{perfil_destino.nome}" com sucesso!'
    }), 200






@api_bp.route('/gestores/<int:usuario_id>/senha', methods=['PUT'])
@requer_permissao('gestao_perfis')
def atualizar_senha_gestor(usuario_id):

    data = request.json or {}
    nova_senha = str(data.get('nova_senha', '')).strip()
    if len(nova_senha) < 6:
        return jsonify({'sucesso': False, 'mensagem': 'A nova senha deve ter no mínimo 6 caracteres.'}), 400

    db = get_db()
    user = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not user:
        return jsonify({'sucesso': False, 'mensagem': 'Usuário não encontrado.'}), 404

    user.senha_hash = generate_password_hash(nova_senha)
    db.commit()
    return jsonify({'sucesso': True, 'mensagem': 'Senha redefinida com sucesso!'}), 200


@api_bp.route('/gestores/<int:usuario_id>/alternar-status', methods=['PUT'])
@requer_permissao('gestao_perfis')
def alternar_status_gestor(usuario_id):

    if usuario_id == session.get('usuario_id'):
        return jsonify({'sucesso': False, 'mensagem': 'Você não pode bloquear sua própria conta.'}), 400

    db = get_db()
    user = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not user:
        return jsonify({'sucesso': False, 'mensagem': 'Usuário não encontrado.'}), 404

    if user.role == 'ROOT' and user.ativo:
        total_roots = (
            db.query(func.count(Usuario.id))
            .filter(Usuario.role == 'ROOT', Usuario.ativo.is_(True))
            .scalar() or 0
        )
        if total_roots <= 1:
            return jsonify({'sucesso': False, 'mensagem': 'Não é possível bloquear o único ROOT ativo.'}), 400

    user.ativo = not user.ativo
    db.commit()
    return jsonify({
        'sucesso': True,
        'mensagem': f'Acesso {"ativado" if user.ativo else "bloqueado"} com sucesso!',
        'ativo': user.ativo
    }), 200


@api_bp.route('/etl/executar', methods=['POST'])
@requer_permissao('integracao_senior')
def executar_etl():
    data = request.json or {}
    tipo = str(data.get('tipo', 'faltas')).strip().lower()

    if tipo == 'estrutura':
        res = executar_task_estrutura()
    elif tipo == 'censo':
        res = executar_task_censo()
    else:
        res = executar_task_faltas()

    status_code = 200 if res.get('sucesso') else 500
    return jsonify(res), status_code


@api_bp.route('/etl/agendamentos', methods=['GET'])
@requer_permissao('integracao_senior')
def listar_agendamentos_etl():

    return jsonify({
        'sucesso': True,
        'agendamentos': obter_status_agendadores()
    }), 200


@api_bp.route('/etl/agendamentos/<string:task_name>', methods=['POST', 'DELETE'])
@requer_permissao('integracao_senior')
def configurar_agendamento_etl(task_name):

    if request.method == 'DELETE':
        res = parar_agendador_tarefa(task_name)
        return jsonify(res), (200 if res['sucesso'] else 400)

    data = request.json or {}
    try:
        intervalo_horas = float(data.get('intervalo_horas', 2.0))
    except (TypeError, ValueError):
        return jsonify({'sucesso': False, 'mensagem': 'Intervalo inválido.'}), 400

    res = iniciar_agendador_tarefa(task_name=task_name, intervalo_horas=intervalo_horas)
    return jsonify(res), (200 if res['sucesso'] else 400)


@api_bp.route('/etl/terminal/logs', methods=['GET', 'DELETE'])
@requer_permissao('integracao_senior')
def terminal_logs_etl():

    if request.method == 'DELETE':
        limpar_logs_terminal()
        return jsonify({'sucesso': True}), 200

    after_id = request.args.get('after_id', 0, type=int)
    dados = obter_logs_terminal(after_id=after_id)
    return jsonify({'sucesso': True, **dados}), 200


@api_bp.route('/etl/sql/schema', methods=['GET'])
@requer_permissao('integracao_senior')
def obter_schema_sql_autocomplete():

    db = get_db()
    rows = db.execute(text("""
        SELECT table_name, column_name
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position
    """)).fetchall()

    schema_map = {}
    for table_name, column_name in rows:
        schema_map.setdefault(table_name, []).append(column_name)

    return jsonify({
        'sucesso': True,
        'tables': schema_map
    }), 200


@api_bp.route('/etl/sql/executar', methods=['POST'])
@requer_permissao('integracao_senior')
def executar_sql_console():

    data = request.json or {}
    sql_raw = str(data.get('sql') or '').strip()

    if not sql_raw:
        return jsonify({'sucesso': False, 'mensagem': 'Digite uma consulta SELECT antes de executar.'}), 400

    sql_sem_comentarios = re.sub(r'--.*?$|/\*.*?\*/', '', sql_raw, flags=re.MULTILINE | re.DOTALL).strip()
    sql_limpo = sql_sem_comentarios.rstrip(';').strip()

    if ';' in sql_limpo:
        return jsonify({
            'sucesso': False,
            'mensagem': 'Por segurança, execute apenas uma consulta SELECT por vez.'
        }), 400

    primeira_palavra = sql_limpo.split()[0].upper() if sql_limpo.split() else ''
    if primeira_palavra not in ('SELECT', 'WITH'):
        return jsonify({
            'sucesso': False,
            'mensagem': 'Console restrito a consultas de leitura (SELECT / WITH).'
        }), 403

    if PALAVRAS_PROIBIDAS_SQL.search(sql_limpo):
        return jsonify({
            'sucesso': False,
            'mensagem': 'Comando bloqueado: operações de escrita ou alteração de estrutura não são permitidas.'
        }), 403

    usuario_nome = session.get('usuario_nome', 'ROOT')
    registrar_log(f"🔎 [READ-ONLY] SQL executado por {usuario_nome}: {sql_limpo[:140]}", nivel="INFO", origem="SQL")

    db = get_db()
    try:
        db.execute(text("SET TRANSACTION READ ONLY"))
        result = db.execute(text(sql_limpo))

        colunas = list(result.keys()) if result.returns_rows else []
        rows_raw = result.fetchmany(200) if result.returns_rows else []
        db.rollback()

        linhas = [
            [val.isoformat() if hasattr(val, 'isoformat') else (str(val) if val is not None else None) for val in r]
            for r in rows_raw
        ]
        registrar_log(f"✅ [SQL] Retornadas {len(linhas)} linha(s).", nivel="SUCCESS", origem="SQL")
        return jsonify({
            'sucesso': True,
            'colunas': colunas,
            'linhas': linhas,
            'total': len(linhas),
            'mensagem': f'{len(linhas)} registro(s) retornado(s) (modo somente leitura • limite 200).'
        }), 200

    except Exception as e:
        db.rollback()
        registrar_log(f"❌ [SQL] Erro: {str(e)}", nivel="ERROR", origem="SQL")
        return jsonify({'sucesso': False, 'mensagem': f'Erro SQL: {str(e)}'}), 400


@api_bp.route('/dashboard/metricas', methods=['GET'])
@requer_permissao('faltas_visao_global', 'faltas_analisar')
def dashboard_metricas():
    id_user = session.get('usuario_id')
    db = get_db()
    stats_rows = (
        db.query(OcorrenciaFalta.status, func.count(OcorrenciaFalta.id))
        .group_by(OcorrenciaFalta.status)
        .all()
    )
    stats_map = dict(stats_rows)

    total_gestores = (
        db.query(func.count(Usuario.id))
        .filter(Usuario.role == 'GESTOR', Usuario.ativo.is_(True))
        .scalar() or 0
    )
    convites_ativos = (
        db.query(func.count(ConviteAcesso.id))
        .filter(ConviteAcesso.status == 'DISPONIVEL')
        .scalar() or 0
    )
    sol_he_pendentes = sum(
        1
        for s in db.query(SolicitacaoHoraExtra)
        .filter(
            SolicitacaoHoraExtra.status == 'PENDENTE',
            SolicitacaoHoraExtra.aprovador_usuario_id == int(id_user),
        )
        .all()
        for it in _normalizar_itens_solicitacao_he(s)
        if it['status'] == 'PENDENTE'
    )

    return jsonify({
        'sucesso': True,
        'kpis': {
            'pendentes': stats_map.get('PENDENTE', 0),
            'analisadas': stats_map.get('ANALISADA', 0),
            'gestores_ativos': total_gestores,
            'convites_disponiveis': convites_ativos,
            'solicitacoes_he_pendentes': sol_he_pendentes,
        }
    }), 200


@api_bp.route('/dashboard/powerbi-url', methods=['GET'])
@requer_permissao('dashboard_powerbi')
def obter_url_powerbi():

    return jsonify({
        'sucesso': True,
        'url': 'https://app.powerbi.com/view?r=eyJrIjoiMjAwNDc1ZTEtYzQ3OC00MTUyLWI4NjMtOTJhZDEwNDczNDdjIiwidCI6ImNlMDNjMzhjLTgxYjYtNDdmNC1hMTZmLTk4MWZmMWQzMjU3MCJ9'
    }), 200


# ==============================================================================
# PROGRAMAÇÃO ASSISTENCIAL (GESTOR) & SOLICITAÇÕES DE HORA EXTRA
# ==============================================================================
@api_bp.route('/programacao-assistencial/contexto', methods=['GET'])
def contexto_programacao_assistencial():
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    unidades_censo = (
        db.query(CensoInternacaoUnidade)
        .order_by(CensoInternacaoUnidade.nome_unidade.asc())
        .all()
    )

    if not unidades_censo:
        return jsonify({
            'sucesso': False,
            'mensagem': 'Nenhuma unidade encontrada na tabela de censo. Execute a sincronização da planilha primeiro.'
        }), 404

    nomes_disponiveis = [u.nome_unidade for u in unidades_censo]
    unidade_sel = str(request.args.get('nome_unidade') or '').strip()
    if not unidade_sel or unidade_sel not in set(nomes_disponiveis):
        unidade_sel = nomes_disponiveis[0]

    data_str = str(request.args.get('data') or '').strip()
    turno_raw = str(request.args.get('turno') or '').strip().upper()
    turno = turno_raw if turno_raw in ('DIURNO', 'NOTURNO') else None

    hoje_br = (datetime.now(timezone.utc) - timedelta(hours=3)).date()
    try:
        data_prog = datetime.strptime(data_str, '%Y-%m-%d').date() if data_str else hoje_br
    except ValueError:
        data_prog = hoje_br

    censo_obj = next((u for u in unidades_censo if u.nome_unidade == unidade_sel), None)
    censo_payload = {
        'qtd_internacao': censo_obj.qtd_internacao if censo_obj else 0,
        'atualizado_em': (
            (censo_obj.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M')
            if censo_obj and censo_obj.atualizado_em else None
        ),
    }

    leito_cad = (
        db.query(LeitoFisicoUnidade)
        .filter(
            or_(
                func.lower(LeitoFisicoUnidade.nome_setor) == unidade_sel.lower(),
                LeitoFisicoUnidade.setor_normalizado == _normalizar_texto_setor(unidade_sel),
            )
        )
        .first()
    )
    leitos_sugeridos = int(leito_cad.total_leitos or leito_cad.qtd_leitos or 0) if leito_cad else 0

    prog_payload = None
    if turno:
        prog_existente = (
            db.query(ProgramacaoAssistencial)
            .options(selectinload(ProgramacaoAssistencial.remanejamentos))
            .filter(
                ProgramacaoAssistencial.nome_unidade == unidade_sel,
                ProgramacaoAssistencial.data_programacao == data_prog,
                ProgramacaoAssistencial.turno == turno,
            )
            .first()
        )

        if prog_existente:
            detalhes_novos = []
            if prog_existente.detalhe_colaboradores_novos:
                try:
                    detalhes_novos = json.loads(prog_existente.detalhe_colaboradores_novos)
                except Exception:
                    detalhes_novos = []

            sol_he_existente = (
                db.query(SolicitacaoHoraExtra)
                .filter(SolicitacaoHoraExtra.programacao_id == prog_existente.id)
                .order_by(SolicitacaoHoraExtra.id.desc())
                .first()
            )
            sol_he_payload = None
            if sol_he_existente:
                justs_he = []
                if sol_he_existente.justificativas_json:
                    try:
                        justs_he = json.loads(sol_he_existente.justificativas_json)
                    except Exception:
                        justs_he = []
                sol_he_payload = {
                    'id': sol_he_existente.id,
                    'grupo_aprovador': sol_he_existente.grupo_aprovador,
                    'aprovador_nome': sol_he_existente.aprovador_nome,
                    'qtd_horas_extras': sol_he_existente.qtd_horas_extras,
                    'justificativas': justs_he,
                    'status': sol_he_existente.status,
                    'motivo_resposta': sol_he_existente.motivo_resposta or '',
                }

            eh_rascunho = (
                prog_existente.qtd_colaboradores_programados == 0
                and str(prog_existente.observacao or '').startswith('[Rascunho automático')
            )

            prog_payload = {
                'id': prog_existente.id,
                'eh_rascunho': eh_rascunho,
                'turno': prog_existente.turno,
                'qtd_colaboradores_programados': prog_existente.qtd_colaboradores_programados,
                'qtd_aux_12h': prog_existente.qtd_aux_12h or prog_existente.qtd_colaboradores_programados,
                'qtd_aux_6h_manha': prog_existente.qtd_aux_6h_manha or 0,
                'qtd_aux_6h_tarde': prog_existente.qtd_aux_6h_tarde or 0,
                'tem_colaboradores_novos': bool(prog_existente.tem_colaboradores_novos),
                'qtd_colaboradores_novos': prog_existente.qtd_colaboradores_novos or 0,
                'pacientes_colaboradores_novos': prog_existente.pacientes_colaboradores_novos or 0,
                'detalhe_colaboradores_novos': detalhes_novos,
                'leitos_fisicos': prog_existente.leitos_fisicos or leitos_sugeridos,
                'leitos_bloqueados': prog_existente.leitos_bloqueados,
                'observacao': '' if eh_rascunho else (prog_existente.observacao or ''),
                'atualizado_em': (
                    (prog_existente.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M')
                    if prog_existente.atualizado_em else ''
                ),
                'remanejamentos': [
                    {
                        'tipo': r.tipo,
                        'quantidade': r.quantidade,
                        'unidade_contraparte': r.unidade_contraparte,
                        'justificativa': r.justificativa or '',
                        'origem_integrada': bool(r.origem_programacao_id),
                    }
                    for r in prog_existente.remanejamentos
                ],
                'solicitacao_hora_extra': sol_he_payload,
            }

    listas_aut = _obter_listas_autorizacao_ativas(db)

    return jsonify({
        'sucesso': True,
        'data_padrao': data_prog.isoformat(),
        'unidade_selecionada': unidade_sel,
        'leitos_fisicos_sugeridos': leitos_sugeridos,
        'leitos_fisicos_cadastrados': leitos_sugeridos,
        'unidades': [
            {'nome_unidade': u.nome_unidade, 'qtd_internacao': u.qtd_internacao}
            for u in unidades_censo
        ],
        'listas_autorizacao': listas_aut,
        'censo': censo_payload,
        'programacao_existente': prog_payload,
    }), 200


def _buscar_censo_por_nome_unidade(db, nome_unidade: str):
    censo = (
        db.query(CensoInternacaoUnidade)
        .filter(CensoInternacaoUnidade.nome_unidade == nome_unidade)
        .first()
    )
    if censo:
        return censo

    alvo_norm = _normalizar_texto_setor(nome_unidade).replace('°', 'º')
    for item in db.query(CensoInternacaoUnidade).all():
        item_norm = _normalizar_texto_setor(item.nome_unidade).replace('°', 'º')
        if item_norm == alvo_norm:
            return item
    return None

@api_bp.route('/programacao-assistencial', methods=['POST'])
def salvar_programacao_assistencial():
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    data = request.json or {}
    nome_unidade = str(data.get('nome_unidade') or '').strip()
    turno = str(data.get('turno') or '').strip().upper()
    data_str = str(data.get('data_programacao') or '').strip()

    if not nome_unidade or turno not in ('DIURNO', 'NOTURNO') or not data_str:
        return jsonify({'sucesso': False, 'mensagem': 'Informe unidade, data e turno (Diurno ou Noturno).'}), 400

    try:
        data_prog = datetime.strptime(data_str, '%Y-%m-%d').date()
        qtd_aux_12h = max(0, int(data.get('qtd_aux_12h') or 0))
        if turno == 'NOTURNO':
            qtd_aux_6h_manha = 0
            qtd_aux_6h_tarde = 0
            qtd_prog = qtd_aux_12h
        else:
            qtd_aux_6h_manha = max(0, int(data.get('qtd_aux_6h_manha') or 0))
            qtd_aux_6h_tarde = max(0, int(data.get('qtd_aux_6h_tarde') or 0))
            qtd_prog = int(data.get('qtd_colaboradores_programados') or (qtd_aux_12h + qtd_aux_6h_manha + qtd_aux_6h_tarde))
        leitos_fisicos = int(data.get('leitos_fisicos') or 0)
        leitos_bloqueados = int(data.get('leitos_bloqueados') or 0)
    except (TypeError, ValueError):
        return jsonify({'sucesso': False, 'mensagem': 'Valores numéricos inválidos.'}), 400

    if qtd_prog < 1 or leitos_fisicos < 1:
        return jsonify({'sucesso': False, 'mensagem': 'Informe a equipe de Aux/Téc Enfermagem e os leitos disponíveis.'}), 400

    if leitos_bloqueados < 0 or leitos_bloqueados > leitos_fisicos:
        return jsonify({'sucesso': False, 'mensagem': 'Leitos bloqueados não pode exceder os leitos disponíveis.'}), 400

    tem_colab_novos = bool(data.get('tem_colaboradores_novos'))
    detalhes_novos_raw = data.get('detalhe_colaboradores_novos') or []
    qtd_colab_novos = 0
    pac_colab_novos = 0
    detalhes_novos_limpos = []

    if tem_colab_novos:
        for idx, item in enumerate(detalhes_novos_raw, start=1):
            try:
                qtd_pac_item = int(item.get('pacientes') or 0)
            except (TypeError, ValueError):
                qtd_pac_item = 0
            if qtd_pac_item < 1:
                return jsonify({
                    'sucesso': False,
                    'mensagem': f'Informe a quantidade de pacientes do Colaborador {idx:02d}.'
                }), 400
            detalhes_novos_limpos.append({'colaborador': idx, 'pacientes': qtd_pac_item})
            pac_colab_novos += qtd_pac_item
        qtd_colab_novos = len(detalhes_novos_limpos)
        if qtd_colab_novos < 1:
            return jsonify({'sucesso': False, 'mensagem': 'Informe a quantidade de colaboradores novos.'}), 400

    remanejamentos_raw = data.get('remanejamentos') or []
    itens_proprios_dict = []

    for item in remanejamentos_raw:
        tipo_rem = str(item.get('tipo') or '').strip().upper()
        qtd_rem = int(item.get('quantidade') or 0)
        contra_nome = str(item.get('unidade_contraparte') or '').strip()
        just_rem = str(item.get('justificativa') or '').strip() or None
        if tipo_rem not in ('EMPRESTIMO', 'RECEBIMENTO') or qtd_rem < 1 or not contra_nome or contra_nome == nome_unidade:
            continue
        itens_proprios_dict.append({
            'tipo': tipo_rem,
            'quantidade': qtd_rem,
            'unidade_contraparte': contra_nome,
            'justificativa': just_rem,
            'origem_integrada': bool(item.get('origem_integrada')),
        })

    hora_extra_info = data.get('hora_extra') or {}
    sol_he_ativa = bool(hora_extra_info.get('ativo'))
    aprovador_uid = None
    aprovador_he_nome = ''
    aprovador_grupo = 'GESTOR'
    qtd_he_solicitada = 0
    itens_he_solicitada = []

    if sol_he_ativa:
        try:
            aprovador_uid = int(hora_extra_info.get('aprovador_usuario_id') or 0)
        except (TypeError, ValueError):
            aprovador_uid = 0

        if not aprovador_uid:
            return jsonify({'sucesso': False, 'mensagem': 'Selecione para qual gestor solicitar a Hora Extra.'}), 400

        aprovador_row = (
            db.query(Usuario.id, Usuario.role, Colaborador.nome)
            .join(Colaborador, Usuario.colaborador_id == Colaborador.id)
            .filter(Usuario.id == aprovador_uid, Usuario.ativo.is_(True))
            .first()
        )
        if not aprovador_row:
            return jsonify({'sucesso': False, 'mensagem': 'Perfil aprovador selecionado não encontrado ou inativo.'}), 400

        aprovador_he_nome = aprovador_row.nome
        aprovador_grupo = (aprovador_row.role or 'GESTOR').upper()
        itens_he_raw = hora_extra_info.get('itens') or []
        try:
            qtd_he_solicitada = max(1, int(hora_extra_info.get('quantidade') or len(itens_he_raw) or 1))
        except (TypeError, ValueError):
            qtd_he_solicitada = 1

        if itens_he_raw:
            for idx_h, it_h in enumerate(itens_he_raw, start=1):
                j_txt = str(it_h.get('justificativa') or '').strip()
                if not j_txt:
                    return jsonify({'sucesso': False, 'mensagem': f'Informe a justificativa da Hora Extra {idx_h:02d}.'}), 400
                itens_he_solicitada.append({
                    'numero': str(it_h.get('numero') or f"{idx_h:02d}"),
                    'justificativa': j_txt,
                    'status': 'PENDENTE',
                    'motivo_resposta': '',
                    'respondido_por': None,
                    'respondido_em': None,
                })
        else:
            just_unica = str(hora_extra_info.get('justificativa') or '').strip()
            if not just_unica:
                return jsonify({'sucesso': False, 'mensagem': 'Informe a justificativa da solicitação de Hora Extra.'}), 400
            itens_he_solicitada = [{
                'numero': '01',
                'justificativa': just_unica,
                'status': 'PENDENTE',
                'motivo_resposta': '',
                'respondido_por': None,
                'respondido_em': None,
            }]

    censo = _buscar_censo_por_nome_unidade(db, nome_unidade)
    pacientes_censo = int(censo.qtd_internacao or 0) if censo else 0
    try:
        pacientes_manual = max(0, int(data.get('pacientes_internados_manual') or 0))
    except (TypeError, ValueError):
        pacientes_manual = 0

    pacientes_internados = pacientes_censo if pacientes_censo > 0 else pacientes_manual
    observacao_txt = str(data.get('observacao') or '').strip() or None
    detalhe_novos_json = json.dumps(detalhes_novos_limpos) if tem_colab_novos else None

    try:
        prog = (
            db.query(ProgramacaoAssistencial)
            .filter(
                ProgramacaoAssistencial.nome_unidade == nome_unidade,
                ProgramacaoAssistencial.data_programacao == data_prog,
                ProgramacaoAssistencial.turno == turno,
            )
            .with_for_update()
            .first()
        )

        agora_utc = datetime.now(timezone.utc)
        if not prog:
            prog = ProgramacaoAssistencial(
                nome_unidade=nome_unidade,
                gestor_id=id_user,
                data_programacao=data_prog,
                turno=turno,
                qtd_colaboradores_programados=qtd_prog,
                qtd_aux_12h=qtd_aux_12h,
                qtd_aux_6h_manha=qtd_aux_6h_manha,
                qtd_aux_6h_tarde=qtd_aux_6h_tarde,
                tem_colaboradores_novos=tem_colab_novos,
                qtd_colaboradores_novos=qtd_colab_novos,
                pacientes_colaboradores_novos=pac_colab_novos,
                detalhe_colaboradores_novos=detalhe_novos_json,
                leitos_fisicos=leitos_fisicos,
                leitos_bloqueados=leitos_bloqueados,
                qtd_emprestados=0,
                qtd_recebidos=0,
                qtd_colaboradores_efetivos=qtd_prog,
                pacientes_internados=pacientes_internados,
                leitos_operacionais=max(0, leitos_fisicos - leitos_bloqueados),
                leitos_vagos=0,
                taxa_ocupacao=0,
                pacientes_por_colaborador=0,
                leitos_por_colaborador=0,
                observacao=observacao_txt,
                criado_em=agora_utc,
                atualizado_em=agora_utc,
            )
            db.add(prog)
            db.flush()
        else:
            db.query(RemanejamentoAssistencial).filter(
                RemanejamentoAssistencial.programacao_id == prog.id,
                RemanejamentoAssistencial.origem_programacao_id.is_(None),
            ).delete(synchronize_session=False)

            prog.gestor_id = id_user
            prog.qtd_colaboradores_programados = qtd_prog
            prog.qtd_aux_12h = qtd_aux_12h
            prog.qtd_aux_6h_manha = qtd_aux_6h_manha
            prog.qtd_aux_6h_tarde = qtd_aux_6h_tarde
            prog.tem_colaboradores_novos = tem_colab_novos
            prog.qtd_colaboradores_novos = qtd_colab_novos
            prog.pacientes_colaboradores_novos = pac_colab_novos
            prog.detalhe_colaboradores_novos = detalhe_novos_json
            prog.leitos_fisicos = leitos_fisicos
            prog.leitos_bloqueados = leitos_bloqueados
            prog.pacientes_internados = pacientes_internados
            prog.observacao = observacao_txt
            prog.atualizado_em = agora_utc

        itens_para_espelhar = []
        for item in itens_proprios_dict:
            if item.get('origem_integrada'):
                continue
            db.add(RemanejamentoAssistencial(
                programacao_id=prog.id,
                origem_programacao_id=None,
                tipo=item['tipo'],
                quantidade=item['quantidade'],
                unidade_contraparte=item['unidade_contraparte'],
                justificativa=item.get('justificativa'),
            ))
            itens_para_espelhar.append(item)

        db.flush()

        _sincronizar_contrapartes_remanejamento(
            db=db,
            prog_origem=prog,
            itens_proprios=itens_para_espelhar,
            usuario_id=id_user,
            agora_utc=agora_utc,
        )

        _recalcular_saldos_programacao(db, prog)

        if prog.qtd_colaboradores_efetivos < 1:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'O total de colaboradores efetivos no turno não pode ser menor que 1.'}), 400

        sol_existente = (
            db.query(SolicitacaoHoraExtra)
            .filter(SolicitacaoHoraExtra.programacao_id == prog.id)
            .with_for_update()
            .first()
        )

        if sol_he_ativa:
            if not sol_existente:
                sol_existente = SolicitacaoHoraExtra(
                    programacao_id=prog.id,
                    nome_unidade=nome_unidade,
                    data_programacao=data_prog,
                    turno=turno,
                    solicitante_usuario_id=id_user,
                    grupo_aprovador=aprovador_grupo,
                    aprovador_nome=aprovador_he_nome,
                    aprovador_coordenador_id=None,
                    aprovador_usuario_id=aprovador_uid,
                    qtd_horas_extras=qtd_he_solicitada,
                    justificativas_json=json.dumps(itens_he_solicitada, ensure_ascii=False),
                    status='PENDENTE',
                    criado_em=agora_utc,
                    atualizado_em=agora_utc,
                )
                db.add(sol_existente)
            else:
                sol_existente.solicitante_usuario_id = id_user
                sol_existente.grupo_aprovador = aprovador_grupo
                sol_existente.aprovador_nome = aprovador_he_nome
                sol_existente.aprovador_coordenador_id = None
                sol_existente.aprovador_usuario_id = aprovador_uid
                sol_existente.qtd_horas_extras = qtd_he_solicitada
                sol_existente.justificativas_json = json.dumps(itens_he_solicitada, ensure_ascii=False)
                sol_existente.status = 'PENDENTE'
                sol_existente.motivo_resposta = None
                sol_existente.respondido_por_id = None
                sol_existente.respondido_em = None
                sol_existente.atualizado_em = agora_utc
        elif sol_existente:
            db.delete(sol_existente)

        db.commit()
        msg_ok = f'Programação Assistencial ({turno}) registrada com sucesso!'
        if sol_he_ativa:
            msg_ok += f' Solicitação de {qtd_he_solicitada} Hora(s) Extra(s) enviada para {aprovador_he_nome}.'
        return jsonify({
            'sucesso': True,
            'mensagem': msg_ok,
        }), 200
    except Exception as e:
        db.rollback()
        print(f"❌ [ERRO SALVAR PROGRAMACAO] {e}")
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao salvar programação: {str(e)}'}), 500


def _normalizar_itens_solicitacao_he(sol):
    itens = []
    if sol.justificativas_json:
        try:
            raw = json.loads(sol.justificativas_json)
            if isinstance(raw, list):
                for idx, item in enumerate(raw):
                    if isinstance(item, dict):
                        st = str(item.get('status') or sol.status or 'PENDENTE').strip().upper()
                        if st not in ('PENDENTE', 'APROVADA', 'RECUSADA'):
                            st = 'PENDENTE'
                        itens.append({
                            'numero': str(item.get('numero') or f"{idx + 1:02d}").strip(),
                            'justificativa': str(item.get('justificativa') or '').strip(),
                            'status': st,
                            'motivo_resposta': str(item.get('motivo_resposta') or '').strip(),
                            'conduta_recusa': str(item.get('conduta_recusa') or '').strip().upper(),
                            'unidade_origem_remanejamento': str(item.get('unidade_origem_remanejamento') or '').strip(),
                            'respondido_por': str(item.get('respondido_por') or '').strip(),
                            'respondido_em': str(item.get('respondido_em') or '').strip(),
                        })
        except Exception:
            itens = []

    if not itens:
        qtd = max(1, int(sol.qtd_horas_extras or 1))
        st_geral = str(sol.status or 'PENDENTE').strip().upper()
        if st_geral not in ('PENDENTE', 'APROVADA', 'RECUSADA'):
            st_geral = 'PENDENTE'
        just_base = str(sol.justificativa or '').strip()
        for i in range(qtd):
            itens.append({
                'numero': f"{i + 1:02d}",
                'justificativa': just_base,
                'status': st_geral,
                'motivo_resposta': str(sol.motivo_resposta or '').strip(),
                'conduta_recusa': '',
                'unidade_origem_remanejamento': '',
                'respondido_por': '',
                'respondido_em': '',
            })
    return itens
@api_bp.route('/programacao-assistencial/historico', methods=['GET'])
def historico_programacao_assistencial():
    id_user = session.get('usuario_id')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    uid_int = int(id_user)

    query = (
        db.query(ProgramacaoAssistencial)
        .options(
            joinedload(ProgramacaoAssistencial.remanejamentos),
            joinedload(ProgramacaoAssistencial.gestor).joinedload(Usuario.colaborador),
        )
        .order_by(
            ProgramacaoAssistencial.data_programacao.desc(),
            ProgramacaoAssistencial.atualizado_em.desc(),
        )
    )

    if not usuario_tem_escopo_global():
        cc_rows = (
            db.query(CentroCusto.codigo_cc, CentroCusto.nome)
            .join(UsuarioCentroCusto, UsuarioCentroCusto.centro_custo_id == CentroCusto.id)
            .filter(UsuarioCentroCusto.usuario_id == uid_int, CentroCusto.ativo.is_(True))
            .all()
        )
        unidades_censo = [u[0] for u in db.query(CensoInternacaoUnidade.nome_unidade).all() if u[0]]
        permitidas = set()
        for cod_cc, nome_cc in cc_rows:
            if nome_cc:
                permitidas.add(nome_cc)
                nome_norm = _normalizar_texto_setor(nome_cc)
                for u_nome in unidades_censo:
                    u_norm = _normalizar_texto_setor(u_nome)
                    if nome_norm and (nome_norm == u_norm or nome_norm in u_norm or u_norm in nome_norm):
                        permitidas.add(u_nome)
            if cod_cc:
                cod_str = str(cod_cc).strip()
                for u_nome in unidades_censo:
                    if cod_str and cod_str in str(u_nome):
                        permitidas.add(u_nome)

        if permitidas:
            query = query.filter(
                or_(
                    ProgramacaoAssistencial.nome_unidade.in_(list(permitidas)),
                    ProgramacaoAssistencial.gestor_id == uid_int,
                )
            )
        else:
            query = query.filter(ProgramacaoAssistencial.gestor_id == uid_int)

    registros = query.limit(120).all()
    prog_ids = [r.id for r in registros]

    sols_por_prog = {}
    if prog_ids:
        sols = (
            db.query(SolicitacaoHoraExtra)
            .options(joinedload(SolicitacaoHoraExtra.respondido_por).joinedload(Usuario.colaborador))
            .filter(SolicitacaoHoraExtra.programacao_id.in_(prog_ids))
            .order_by(SolicitacaoHoraExtra.id.desc())
            .all()
        )
        for s in sols:
            if s.programacao_id not in sols_por_prog:
                resp_nome = ''
                if s.respondido_por:
                    resp_nome = (
                        s.respondido_por.colaborador.nome
                        if s.respondido_por.colaborador
                        else f"Usuário #{s.respondido_por.id}"
                    )
                resp_em_br = (
                    (s.respondido_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M')
                    if s.respondido_em
                    else ''
                )
                sols_por_prog[s.programacao_id] = {
                    'id': s.id,
                    'status': s.status,
                    'qtd_horas_extras': s.qtd_horas_extras,
                    'aprovador_nome': s.aprovador_nome,
                    'motivo_resposta': s.motivo_resposta or '',
                    'respondido_por': resp_nome,
                    'respondido_em': resp_em_br,
                    'justificativas': _normalizar_itens_solicitacao_he(s),
                }

    condutas_map = {}
    if registros:
        try:
            unidades_set = list({r.nome_unidade for r in registros if r.nome_unidade})
            datas_set = list({r.data_programacao for r in registros if r.data_programacao})
            condutas_sql = db.execute(text("""
                SELECT
                    oc.id,
                    oc.nome_unidade,
                    oc.data_programacao,
                    oc.turno,
                    oc.ocorrencia_ausencia,
                    oc.ocorrencia_cancelamento_emprestimo,
                    oc.conduta_tipo,
                    oc.conduta_label,
                    oc.conduta_detalhe,
                    oc.atualizado_em,
                    COALESCE(c.nome, 'Administrador') AS autor_nome
                FROM ocorrencias_condutas_assistenciais oc
                LEFT JOIN usuarios u ON u.id = oc.registrado_por_id
                LEFT JOIN colaboradores c ON c.id = u.colaborador_id
                WHERE oc.nome_unidade = ANY(:unidades)
                  AND oc.data_programacao = ANY(:datas)
            """), {'unidades': unidades_set, 'datas': datas_set}).fetchall()

            for row in condutas_sql:
                ocorr_lista = []
                if row.ocorrencia_ausencia:
                    ocorr_lista.append('Ausência')
                if row.ocorrencia_cancelamento_emprestimo:
                    ocorr_lista.append('Cancelamento de empréstimo')
                resumo_txt = f"{row.conduta_label} ({row.conduta_detalhe})" if row.conduta_detalhe else row.conduta_label
                dt_fmt = (row.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if row.atualizado_em else '--'
                chave = (row.nome_unidade, row.data_programacao, (row.turno or '').strip().upper())
                condutas_map[chave] = {
                    'id': row.id,
                    'ocorrencia_ausencia': bool(row.ocorrencia_ausencia),
                    'ocorrencia_cancelamento_emprestimo': bool(row.ocorrencia_cancelamento_emprestimo),
                    'ocorrencias_lista': ocorr_lista,
                    'conduta_tipo': row.conduta_tipo,
                    'conduta_label': row.conduta_label,
                    'conduta_detalhe': row.conduta_detalhe or '',
                    'resumo_completo': resumo_txt,
                    'registrado_por': row.autor_nome,
                    'atualizado_em': dt_fmt,
                }
        except Exception:
            db.rollback()
            condutas_map = {}

    payload = []
    for r in registros:
        gestor_nome = (
            r.gestor.colaborador.nome
            if (r.gestor and r.gestor.colaborador)
            else f"Usuário #{r.gestor_id}"
        )
        atualizado_br = (
            (r.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M')
            if r.atualizado_em
            else ''
        )
        detalhe_novos = []
        if r.detalhe_colaboradores_novos:
            try:
                detalhe_novos = json.loads(r.detalhe_colaboradores_novos)
            except Exception:
                detalhe_novos = []

        conduta_obj = condutas_map.get((r.nome_unidade, r.data_programacao, (r.turno or '').strip().upper()))
        payload.append({
            'id': r.id,
            'nome_unidade': r.nome_unidade,
            'data_iso': r.data_programacao.strftime('%Y-%m-%d'),
            'data_br': r.data_programacao.strftime('%d/%m/%Y'),
            'turno': r.turno,
            'gestor_nome': gestor_nome,
            'atualizado_em': atualizado_br,
            'qtd_programados': r.qtd_colaboradores_programados,
            'qtd_aux_12h': r.qtd_aux_12h or 0,
            'qtd_aux_6h_manha': r.qtd_aux_6h_manha or 0,
            'qtd_aux_6h_tarde': r.qtd_aux_6h_tarde or 0,
            'qtd_emprestados': r.qtd_emprestados or 0,
            'qtd_recebidos': r.qtd_recebidos or 0,
            'qtd_efetivos': r.qtd_colaboradores_efetivos or 0,
            'tem_colaboradores_novos': bool(r.tem_colaboradores_novos),
            'qtd_colaboradores_novos': r.qtd_colaboradores_novos or 0,
            'pacientes_colaboradores_novos': r.pacientes_colaboradores_novos or 0,
            'detalhe_colaboradores_novos': detalhe_novos,
            'leitos_fisicos': r.leitos_fisicos or 0,
            'leitos_bloqueados': r.leitos_bloqueados or 0,
            'leitos_operacionais': r.leitos_operacionais or 0,
            'pacientes_internados': r.pacientes_internados or 0,
            'leitos_vagos': r.leitos_vagos or 0,
            'taxa_ocupacao': float(r.taxa_ocupacao or 0),
            'pacientes_por_colaborador': float(r.pacientes_por_colaborador or 0),
            'leitos_por_colaborador': float(r.leitos_por_colaborador or 0),
            'observacao': r.observacao or '',
            'remanejamentos': [
                {
                    'id': rem.id,
                    'tipo': rem.tipo,
                    'quantidade': rem.quantidade,
                    'unidade_contraparte': rem.unidade_contraparte,
                    'justificativa': rem.justificativa or '',
                    'origem_integrada': bool(rem.origem_programacao_id is not None or 'Recusa HE' in (rem.justificativa or '')),
                }
                for rem in (r.remanejamentos or [])
            ],
            'solicitacao_hora_extra': sols_por_prog.get(r.id),
            'conduta_assistencial': conduta_obj,
        })

    return jsonify({'sucesso': True, 'relatorios': payload}), 200




@api_bp.route('/censo/sincronizar', methods=['POST'])
def sincronizar_censo_unidades():
    """Recebe o resumo agrupado da planilha CENSO_FUNFARME.XLSX enviado pela VM da TI."""
    api_key_env = os.getenv('CENSO_SYNC_KEY', '').strip().strip("'\"")
    api_key_req = str(request.headers.get('X-API-KEY') or '').strip()

    autorizado_chave = bool(api_key_env and api_key_req and api_key_req == api_key_env)
    autorizado_root = session.get('usuario_perfil') == 'ROOT'

    if not autorizado_chave and not autorizado_root:
        return jsonify({'sucesso': False, 'mensagem': 'Não autorizado para sincronizar censo.'}), 401

    data = request.json or {}
    itens = data.get('unidades') or []
    arquivo_nome = str(data.get('arquivo') or 'CENSO_FUNFARME.XLSX').strip()[:255]

    if not isinstance(itens, list) or not itens:
        return jsonify({'sucesso': False, 'mensagem': 'Payload de unidades vazio.'}), 400

    db = get_db()
    try:
        res = persistir_censo_no_banco(db, itens)
        registrar_log(
            f"🏥 [CENSO] Sincronizado ({arquivo_nome}): {res['unidades_atualizadas']} unidades | "
            f"{res['total_internados']} internados.",
            nivel="SUCCESS",
            origem="CENSO",
        )
        return jsonify({'sucesso': True, 'mensagem': 'Censo sincronizado com sucesso!', **res}), 200
    except Exception as e:
        db.rollback()
        registrar_log(f"❌ [CENSO] Erro na sincronização: {str(e)}", nivel="ERROR", origem="CENSO")
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao sincronizar censo: {str(e)}'}), 500


def _remover_acentos_upper(texto: str) -> str:
    nfd = unicodedata.normalize('NFD', str(texto or '').upper().strip())
    return ''.join(c for c in nfd if unicodedata.category(c) != 'Mn')


def _classificar_unidade_predio(nome_unidade: str) -> dict:
    """
    Extrai Complexo (HB, HCM, OUTROS), Andar (8º ANDAR .. SUBSOLO) e Bloco/Ala
    diretamente do nome da unidade da planilha CENSO_FUNFARME.XLSX.
    """
    un = _remover_acentos_upper(nome_unidade)

    if un.startswith('HCM'):
        complexo = 'HCM'
        complexo_label = 'HCM • Hospital da Criança e Maternidade'
    elif un.startswith('HB'):
        complexo = 'HB'
        complexo_label = 'FUNFARME • Hospital de Base'
    else:
        complexo = 'OUTROS'
        complexo_label = 'Unidades Externas / Ambulatórios / ICA'

    if re.search(r'\b(SS|SSOLO|SUBSOLO)\b', un) or '-SS-' in un:
        andar_cod = 'SUBSOLO'
        andar_label = 'SUBSOLO'
        andar_ordem = 0
    elif 'TERREO' in un:
        andar_cod = 'TERREO'
        andar_label = 'TÉRREO'
        andar_ordem = 1
    else:
        m_andar = re.search(r'\b([1-8])\s*[º°O]?\b', un)
        if m_andar:
            num = int(m_andar.group(1))
            andar_cod = f'{num}_ANDAR'
            andar_label = f'{num}º ANDAR'
            andar_ordem = num + 1
        else:
            andar_cod = 'SEM_ANDAR'
            andar_label = 'ALAS ESPECIAIS'
            andar_ordem = -1

    m_bloco = re.search(r'\bBL(?:OCO)?\.?\s*([A-E])\b', un)
    if m_bloco:
        letra = m_bloco.group(1)
        bloco_cod = f'BLOCO_{letra}'
        bloco_label = f'BLOCO {letra}'
        bloco_ordem = {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5}.get(letra, 9)
    elif 'BLA' in un:
        bloco_cod = 'BLOCO_A'
        bloco_label = 'BLOCO A'
        bloco_ordem = 1
    elif any(k in un for k in ('EMERG', 'TRIAGEM', 'PA SUS', 'URG/EMERG')):
        bloco_cod = 'EMERGENCIA'
        bloco_label = 'EMERGÊNCIA / PA'
        bloco_ordem = 6
    elif any(k in un for k in ('CC-', 'CC ', 'CENTRO CIRURGICO', 'CENTRO OBSTETRICO')):
        bloco_cod = 'CENTRO_CIRURGICO'
        bloco_label = 'CENTRO CIRÚRGICO'
        bloco_ordem = 7
    elif any(k in un for k in ('UTI', 'CARDIOINTENSIVISMO', 'INTENSIVA', 'UCIN')):
        bloco_cod = 'UTI'
        bloco_label = 'TERAPIA INTENSIVA'
        bloco_ordem = 8
    else:
        bloco_cod = 'GERAL'
        bloco_label = 'ENFERMARIA / GERAL'
        bloco_ordem = 9

    return {
        'complexo': complexo,
        'complexo_label': complexo_label,
        'andar_cod': andar_cod,
        'andar_label': andar_label,
        'andar_ordem': andar_ordem,
        'bloco_cod': bloco_cod,
        'bloco_label': bloco_label,
        'bloco_ordem': bloco_ordem,
    }


_TABELA_CONDUTA_GARANTIDA = False


def _garantir_tabela_ocorrencia_conduta(db):
    """Garante a tabela no PostgreSQL uma única vez por processo
    (antes rodava CREATE TABLE + COMMIT a cada carregamento do mapa)."""
    global _TABELA_CONDUTA_GARANTIDA
    if _TABELA_CONDUTA_GARANTIDA:
        return
    db.execute(text("""
        CREATE TABLE IF NOT EXISTS ocorrencias_condutas_assistenciais (
            id SERIAL PRIMARY KEY,
            nome_unidade VARCHAR(180) NOT NULL,
            data_programacao DATE NOT NULL,
            turno VARCHAR(15) NOT NULL,
            ocorrencia_ausencia BOOLEAN NOT NULL DEFAULT FALSE,
            ocorrencia_cancelamento_emprestimo BOOLEAN NOT NULL DEFAULT FALSE,
            conduta_tipo VARCHAR(60) NOT NULL,
            conduta_label VARCHAR(120) NOT NULL,
            conduta_detalhe TEXT NULL,
            registrado_por_id INTEGER NOT NULL,
            criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),
            atualizado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),
            CONSTRAINT uq_ocorr_conduta_unidade_data_turno UNIQUE (nome_unidade, data_programacao, turno)
        );
    """))
    db.commit()
    _TABELA_CONDUTA_GARANTIDA = True


_COLUNAS_CENSO_EXTRAS_GARANTIDAS = False


def _garantir_colunas_censo_extras(db):
    global _COLUNAS_CENSO_EXTRAS_GARANTIDAS
    if _COLUNAS_CENSO_EXTRAS_GARANTIDAS:
        return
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
    db.commit()
    _COLUNAS_CENSO_EXTRAS_GARANTIDAS = True


def _montar_payload_mapa_assistencial(db, data_str: str, turno_raw: str) -> dict:
    """
    Consolida o Censo em tempo real (CENSO_FUNFARME.XLSX) com os resumos enviados
    na Programação Assistencial por Data e Turno.
    """
    _garantir_colunas_censo_extras(db)

    turno = turno_raw if turno_raw in ('DIURNO', 'NOTURNO') else 'DIURNO'
    hoje_br = (datetime.now(timezone.utc) - timedelta(hours=3)).date()
    try:
        data_ref = datetime.strptime(data_str, '%Y-%m-%d').date() if data_str else hoje_br
    except ValueError:
        data_ref = hoje_br

    try:
        configs_mapa = {
            cfg.nome_unidade: bool(cfg.ativo_mapa)
            for cfg in db.query(MapaAssistencialUnidadeConfig).all()
        }
    except Exception:
        db.rollback()
        configs_mapa = {}

    unidades_censo_todas = (
        db.query(CensoInternacaoUnidade)
        .order_by(CensoInternacaoUnidade.nome_unidade.asc())
        .all()
    )
    unidades_censo = [
        u for u in unidades_censo_todas
        if configs_mapa.get(u.nome_unidade, True)
    ]

    programacoes_todas = (
        db.query(ProgramacaoAssistencial)
        .options(
            joinedload(ProgramacaoAssistencial.gestor).joinedload(Usuario.colaborador),
            joinedload(ProgramacaoAssistencial.remanejamentos),
        )
        .filter(
            ProgramacaoAssistencial.data_programacao == data_ref,
            ProgramacaoAssistencial.turno == turno,
        )
        .all()
    )
    programacoes = [
        p for p in programacoes_todas
        if configs_mapa.get(p.nome_unidade, True)
    ]
    prog_por_unidade = {p.nome_unidade: p for p in programacoes}

    _garantir_tabela_ocorrencia_conduta(db)
    condutas_sql = db.execute(text("""
        SELECT
            oc.id,
            oc.nome_unidade,
            oc.ocorrencia_ausencia,
            oc.ocorrencia_cancelamento_emprestimo,
            oc.conduta_tipo,
            oc.conduta_label,
            oc.conduta_detalhe,
            oc.atualizado_em,
            COALESCE(c.nome, 'Administrador') AS autor_nome
        FROM ocorrencias_condutas_assistenciais oc
        LEFT JOIN usuarios u ON u.id = oc.registrado_por_id
        LEFT JOIN colaboradores c ON c.id = u.colaborador_id
        WHERE oc.data_programacao = :data_ref
          AND oc.turno = :turno
    """), {'data_ref': data_ref, 'turno': turno}).fetchall()

    condutas_por_unidade = {}
    for row in condutas_sql:
        ocorr_lista = []
        if row.ocorrencia_ausencia:
            ocorr_lista.append('Ausência')
        if row.ocorrencia_cancelamento_emprestimo:
            ocorr_lista.append('Cancelamento de empréstimo')
        resumo_txt = f"{row.conduta_label} ({row.conduta_detalhe})" if row.conduta_detalhe else row.conduta_label
        dt_fmt = (row.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if row.atualizado_em else '--'
        condutas_por_unidade[row.nome_unidade] = {
            'id': row.id,
            'ocorrencia_ausencia': bool(row.ocorrencia_ausencia),
            'ocorrencia_cancelamento_emprestimo': bool(row.ocorrencia_cancelamento_emprestimo),
            'ocorrencias_lista': ocorr_lista,
            'conduta_tipo': row.conduta_tipo,
            'conduta_label': row.conduta_label,
            'conduta_detalhe': row.conduta_detalhe or '',
            'resumo_completo': resumo_txt,
            'registrado_por': row.autor_nome,
            'atualizado_em': dt_fmt,
        }

    todos_nomes = sorted(
        {u.nome_unidade for u in unidades_censo} | set(prog_por_unidade.keys())
    )
    censo_map = {u.nome_unidade: u for u in unidades_censo}

    complexos_dict = {}
    resumo_geral = {
        'total_unidades': len(todos_nomes),
        'unidades_programadas': 0,
        'unidades_pendentes': 0,
        'total_internados': 0,
        'total_leitos_fisicos': 0,
        'total_leitos_bloqueados': 0,
        'total_leitos_operacionais': 0,
        'total_leitos_vagos': 0,
        'total_colab_programados': 0,
        'total_colab_efetivos': 0,
        'censo_atualizado_em': None,
    }

    ultima_sync = max((u.atualizado_em for u in unidades_censo_todas if u.atualizado_em), default=None)
    if ultima_sync:
        resumo_geral['censo_atualizado_em'] = (ultima_sync - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M')

    for nome_un in todos_nomes:
        meta = _classificar_unidade_predio(nome_un)
        censo_obj = censo_map.get(nome_un)
        prog_obj = prog_por_unidade.get(nome_un)

        internados_censo = censo_obj.qtd_internacao if censo_obj else 0
        qtd_altas_censo = int(getattr(censo_obj, 'qtd_altas', 0) or 0) if censo_obj else 0
        qtd_cedidos_censo = int(getattr(censo_obj, 'qtd_leitos_cedidos', 0) or 0) if censo_obj else 0
        qtd_regulados_censo = int(getattr(censo_obj, 'qtd_leitos_regulados', 0) or 0) if censo_obj else 0

        if prog_obj:
            resumo_geral['unidades_programadas'] += 1
            internados = prog_obj.pacientes_internados
            leitos_fisicos = prog_obj.leitos_fisicos
            leitos_bloq = prog_obj.leitos_bloqueados
            leitos_op = prog_obj.leitos_operacionais
            leitos_vagos = prog_obj.leitos_vagos
            taxa_ocup = float(prog_obj.taxa_ocupacao or 0)
            qtd_prog = prog_obj.qtd_colaboradores_programados
            qtd_emp = prog_obj.qtd_emprestados
            qtd_rec = prog_obj.qtd_recebidos
            qtd_efet = prog_obj.qtd_colaboradores_efetivos
            pac_colab = float(prog_obj.pacientes_por_colaborador or 0)
            leitos_colab = float(prog_obj.leitos_por_colaborador or 0)

            resumo_geral['total_leitos_fisicos'] += leitos_fisicos
            resumo_geral['total_leitos_bloqueados'] += leitos_bloq
            resumo_geral['total_leitos_operacionais'] += leitos_op
            resumo_geral['total_leitos_vagos'] += leitos_vagos
            resumo_geral['total_colab_programados'] += qtd_prog
            resumo_geral['total_colab_efetivos'] += qtd_efet

            if taxa_ocup >= 95 or pac_colab >= 6.0:
                status_criticidade = 'CRITICO'
            elif taxa_ocup >= 85 or pac_colab >= 4.5:
                status_criticidade = 'ATENCAO'
            else:
                status_criticidade = 'NORMAL'

            detalhe_prog = {
                'programado': True,
                'gestor_nome': (
                    prog_obj.gestor.colaborador.nome
                    if prog_obj.gestor and prog_obj.gestor.colaborador else '--'
                ),
                'atualizado_em': (
                    (prog_obj.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M')
                    if prog_obj.atualizado_em else '--'
                ),
                'qtd_programados': qtd_prog,
                'qtd_emprestados': qtd_emp,
                'qtd_recebidos': qtd_rec,
                'qtd_efetivos': qtd_efet,
                'leitos_fisicos': leitos_fisicos,
                'leitos_bloqueados': leitos_bloq,
                'leitos_operacionais': leitos_op,
                'leitos_vagos': leitos_vagos,
                'taxa_ocupacao': taxa_ocup,
                'pacientes_por_colaborador': pac_colab,
                'leitos_por_colaborador': leitos_colab,
                'observacao': prog_obj.observacao or '',
                'remanejamentos': [
                    {
                        'tipo': r.tipo,
                        'quantidade': r.quantidade,
                        'unidade_contraparte': r.unidade_contraparte,
                    }
                    for r in prog_obj.remanejamentos
                ],
            }
        else:
            resumo_geral['unidades_pendentes'] += 1
            internados = internados_censo
            status_criticidade = 'PENDENTE'
            detalhe_prog = {
                'programado': False,
                'gestor_nome': None,
                'atualizado_em': None,
                'qtd_programados': 0,
                'qtd_emprestados': 0,
                'qtd_recebidos': 0,
                'qtd_efetivos': 0,
                'leitos_fisicos': 0,
                'leitos_bloqueados': 0,
                'leitos_operacionais': 0,
                'leitos_vagos': 0,
                'taxa_ocupacao': 0,
                'pacientes_por_colaborador': 0,
                'leitos_por_colaborador': 0,
                'observacao': '',
                'remanejamentos': [],
            }

        resumo_geral['total_internados'] += internados

        unidade_item = {
            'nome_unidade': nome_un,
            'pacientes_internados': internados,
            'internados_censo_atual': internados_censo,
            'qtd_altas': qtd_altas_censo,
            'qtd_leitos_cedidos': qtd_cedidos_censo,
            'qtd_leitos_regulados': qtd_regulados_censo,
            'status_criticidade': status_criticidade,
            'bloco_cod': meta['bloco_cod'],
            'bloco_label': meta['bloco_label'],
            'conduta_assistencial': condutas_por_unidade.get(nome_un),
            **detalhe_prog,
        }

        comp_entry = complexos_dict.setdefault(meta['complexo'], {
            'complexo': meta['complexo'],
            'complexo_label': meta['complexo_label'],
            'andares_map': {},
        })
        andar_entry = comp_entry['andares_map'].setdefault(meta['andar_cod'], {
            'andar_cod': meta['andar_cod'],
            'andar_label': meta['andar_label'],
            'andar_ordem': meta['andar_ordem'],
            'blocos_map': {},
        })
        bloco_entry = andar_entry['blocos_map'].setdefault(meta['bloco_cod'], {
            'bloco_cod': meta['bloco_cod'],
            'bloco_label': meta['bloco_label'],
            'bloco_ordem': meta['bloco_ordem'],
            'unidades': [],
        })
        bloco_entry['unidades'].append(unidade_item)

    complexos_ordenados = []
    for comp_key in ('HB', 'HCM', 'OUTROS'):
        comp = complexos_dict.get(comp_key)
        if not comp:
            continue
        andares_list = sorted(
            comp['andares_map'].values(),
            key=lambda a: a['andar_ordem'],
            reverse=True,
        )
        for a in andares_list:
            blocos_list = sorted(a['blocos_map'].values(), key=lambda b: b['bloco_ordem'])
            a['blocos'] = blocos_list
            del a['blocos_map']
        complexos_ordenados.append({
            'complexo': comp['complexo'],
            'complexo_label': comp['complexo_label'],
            'andares': andares_list,
        })

    try:
        condutas_catalogo = [
            {
                'codigo': c.codigo,
                'nome': c.nome,
                'tipo_complemento': c.tipo_complemento,
            }
            for c in _garantir_e_listar_condutas_ativas(db)
        ]
    except Exception:
        db.rollback()
        condutas_catalogo = []

    return {
        'sucesso': True,
        'data_iso': data_ref.isoformat(),
        'data_br': data_ref.strftime('%d/%m/%Y'),
        'turno': turno,
        'resumo': resumo_geral,
        'complexos': complexos_ordenados,
        'todas_unidades_nomes': [u.nome_unidade for u in unidades_censo_todas],
        'condutas_catalogo': condutas_catalogo,
    }
@api_bp.route('/root/mapa-assistencial', methods=['GET'])
@requer_permissao('mapa_executivo', 'mapa_integrada')
def root_mapa_assistencial():
    data_str = str(request.args.get('data') or '').strip()
    turno_raw = str(request.args.get('turno') or 'DIURNO').strip().upper()
    db = get_db()
    return jsonify(_montar_payload_mapa_assistencial(db, data_str, turno_raw)), 200

@api_bp.route('/gestor/mapa-integrado', methods=['GET'])
@requer_permissao('mapa_integrada', 'mapa_executivo')
def gestor_mapa_integrado():
    """Rota do módulo INTEGRADO para visualizar o Mapa Assistencial."""
    data_str = str(request.args.get('data') or '').strip()
    turno_raw = str(request.args.get('turno') or 'DIURNO').strip().upper()
    db = get_db()
    return jsonify(_montar_payload_mapa_assistencial(db, data_str, turno_raw)), 200


def _normalizar_texto_setor(texto: str) -> str:
    nfd = unicodedata.normalize('NFD', str(texto or '').replace('\xa0', ' ').upper().strip())
    sem_acento = ''.join(c for c in nfd if unicodedata.category(c) != 'Mn')
    return re.sub(r'\s+', ' ', sem_acento).strip()




def _obter_listas_autorizacao_ativas(db) -> dict[str, list[str]]:
    """Garante os dois grupos (COORDENACAO e PLANTAO_ADM) no banco e retorna ambos."""
    rows = (
        db.query(CoordenadorSupervisor)
        .filter(CoordenadorSupervisor.ativo.is_(True))
        .order_by(CoordenadorSupervisor.nome.asc())
        .all()
    )

    if not rows:
        agora = datetime.now(timezone.utc)
        for nome_padrao in LISTA_COORDENACAO:
            nome_limpo = _normalizar_nome_lista(nome_padrao)
            if nome_limpo:
                db.add(CoordenadorSupervisor(
                    nome=nome_limpo,
                    cargo_funcao='GER/COORD/SUP',
                    ativo=True,
                    criado_em=agora,
                    atualizado_em=agora,
                ))
        for nome_adm in LISTA_PLANTAO_ADM:
            nome_limpo = _normalizar_nome_lista(nome_adm)
            if nome_limpo:
                existe = db.query(CoordenadorSupervisor).filter(
                    func.lower(CoordenadorSupervisor.nome) == nome_limpo.lower()
                ).first()
                if not existe:
                    db.add(CoordenadorSupervisor(
                        nome=nome_limpo,
                        cargo_funcao='PLANTÃO ADM',
                        ativo=True,
                        criado_em=agora,
                        atualizado_em=agora,
                    ))
        db.commit()
        rows = (
            db.query(CoordenadorSupervisor)
            .filter(CoordenadorSupervisor.ativo.is_(True))
            .order_by(CoordenadorSupervisor.nome.asc())
            .all()
        )

    coord_list = []
    plantao_list = []
    for r in rows:
        grupo = _remover_acentos_upper(r.cargo_funcao or 'GER/COORD/SUP')
        if 'PLANTAO' in grupo:
            plantao_list.append(r.nome)
        else:
            coord_list.append(r.nome)

    return {
        'COORDENACAO': coord_list or sorted(list(LISTA_COORDENACAO)),
        'PLANTAO_ADM': plantao_list or sorted(list(LISTA_PLANTAO_ADM)),
    }


def _obter_lista_coordenacao_ativa(db) -> list[str]:
    return _obter_listas_autorizacao_ativas(db)['COORDENACAO']

# ==============================================================================
# HELPERS DE DÉBITO / CRÉDITO (PARTIDA DOBRADA) NA PROGRAMAÇÃO ASSISTENCIAL
# ==============================================================================
def _recalcular_saldos_programacao(db, prog: ProgramacaoAssistencial):
    """Recalcula totais de empréstimo, recebimento, quadro efetivo e indicadores da unidade."""
    rems = (
        db.query(RemanejamentoAssistencial)
        .filter(RemanejamentoAssistencial.programacao_id == prog.id)
        .all()
    )
    qtd_emp = sum(r.quantidade for r in rems if r.tipo == 'EMPRESTIMO')
    qtd_rec = sum(r.quantidade for r in rems if r.tipo == 'RECEBIMENTO')

    prog.qtd_emprestados = qtd_emp
    prog.qtd_recebidos = qtd_rec
    prog.qtd_colaboradores_efetivos = max(0, (prog.qtd_colaboradores_programados or 0) - qtd_emp + qtd_rec)

    leitos_op = max(0, (prog.leitos_fisicos or 0) - (prog.leitos_bloqueados or 0))
    prog.leitos_operacionais = leitos_op
    prog.leitos_vagos = max(0, leitos_op - (prog.pacientes_internados or 0))
    prog.taxa_ocupacao = round(((prog.pacientes_internados or 0) / leitos_op) * 100, 2) if leitos_op > 0 else 0

    efetivos = prog.qtd_colaboradores_efetivos
    prog.pacientes_por_colaborador = round((prog.pacientes_internados or 0) / efetivos, 2) if efetivos > 0 else 0
    prog.leitos_por_colaborador = round(leitos_op / efetivos, 2) if efetivos > 0 else 0


def _obter_ou_criar_rascunho_contraparte(
    db,
    nome_unidade_contra: str,
    data_prog,
    turno: str,
    usuario_id: int,
    agora_utc: datetime,
) -> ProgramacaoAssistencial:
    """
    Busca a Programação Assistencial da unidade contraparte na data/turno.
    Caso ainda não exista, cria automaticamente um rascunho pré-preenchido com
    os leitos físicos cadastrados e o censo MV atual para que o empréstimo/recebimento
    já apareça na tela do gestor da unidade contraparte e no Mapa Assistencial.
    """
    prog_contra = (
        db.query(ProgramacaoAssistencial)
        .filter(
            ProgramacaoAssistencial.nome_unidade == nome_unidade_contra,
            ProgramacaoAssistencial.data_programacao == data_prog,
            ProgramacaoAssistencial.turno == turno,
        )
        .with_for_update()
        .first()
    )
    if prog_contra:
        return prog_contra

    leito_cad = (
        db.query(LeitoFisicoUnidade)
        .filter(
            or_(
                func.lower(LeitoFisicoUnidade.nome_setor) == nome_unidade_contra.lower(),
                LeitoFisicoUnidade.setor_normalizado == _normalizar_texto_setor(nome_unidade_contra),
            )
        )
        .first()
    )
    leitos_fisicos_contra = int(leito_cad.total_leitos or leito_cad.qtd_leitos or 0) if leito_cad else 0

    censo_contra = (
        db.query(CensoInternacaoUnidade)
        .filter(CensoInternacaoUnidade.nome_unidade == nome_unidade_contra)
        .first()
    )
    internados_contra = int(censo_contra.qtd_internacao or 0) if censo_contra else 0
    leitos_vagos_contra = max(0, leitos_fisicos_contra - internados_contra)
    taxa_ocup_contra = round((internados_contra / leitos_fisicos_contra) * 100, 2) if leitos_fisicos_contra > 0 else 0

    prog_contra = ProgramacaoAssistencial(
        nome_unidade=nome_unidade_contra,
        gestor_id=usuario_id,
        data_programacao=data_prog,
        turno=turno,
        qtd_colaboradores_programados=0,
        qtd_aux_12h=0,
        qtd_aux_6h_manha=0,
        qtd_aux_6h_tarde=0,
        tem_colaboradores_novos=False,
        qtd_colaboradores_novos=0,
        pacientes_colaboradores_novos=0,
        detalhe_colaboradores_novos=None,
        leitos_fisicos=leitos_fisicos_contra,
        leitos_bloqueados=0,
        qtd_emprestados=0,
        qtd_recebidos=0,
        qtd_colaboradores_efetivos=0,
        pacientes_internados=internados_contra,
        leitos_operacionais=leitos_fisicos_contra,
        leitos_vagos=leitos_vagos_contra,
        taxa_ocupacao=taxa_ocup_contra,
        pacientes_por_colaborador=0,
        leitos_por_colaborador=0,
        observacao="[Rascunho automático via movimentação integrada]",
        criado_em=agora_utc,
        atualizado_em=agora_utc,
    )
    db.add(prog_contra)
    db.flush()
    return prog_contra


def _sincronizar_contrapartes_remanejamento(
    db,
    prog_origem: ProgramacaoAssistencial,
    itens_proprios: list[dict],
    usuario_id: int,
    agora_utc: datetime,
):
    """
    Garante partida dobrada (débito e crédito):
    - Remove espelhos anteriores gerados por `prog_origem.id` e recalcula as unidades antigas.
    - Para cada novo item próprio (EMPRESTIMO ou RECEBIMENTO), cria o espelho invertido
      na unidade contraparte e recalcula os saldos de ambos os lados.
    """
    espelhos_antigos = (
        db.query(RemanejamentoAssistencial)
        .filter(RemanejamentoAssistencial.origem_programacao_id == prog_origem.id)
        .all()
    )
    prog_ids_afetadas = {e.programacao_id for e in espelhos_antigos}

    if espelhos_antigos:
        db.query(RemanejamentoAssistencial).filter(
            RemanejamentoAssistencial.origem_programacao_id == prog_origem.id
        ).delete(synchronize_session=False)
        db.flush()

    for item in itens_proprios:
        contra_nome = item['unidade_contraparte']
        tipo_inverso = 'RECEBIMENTO' if item['tipo'] == 'EMPRESTIMO' else 'EMPRESTIMO'
        prog_contra = _obter_ou_criar_rascunho_contraparte(
            db=db,
            nome_unidade_contra=contra_nome,
            data_prog=prog_origem.data_programacao,
            turno=prog_origem.turno,
            usuario_id=usuario_id,
            agora_utc=agora_utc,
        )
        prog_ids_afetadas.add(prog_contra.id)

        just_espelho = item.get('justificativa') or f"Movimentação integrada com {prog_origem.nome_unidade}"
        db.add(RemanejamentoAssistencial(
            programacao_id=prog_contra.id,
            origem_programacao_id=prog_origem.id,
            tipo=tipo_inverso,
            quantidade=item['quantidade'],
            unidade_contraparte=prog_origem.nome_unidade,
            justificativa=just_espelho,
        ))

    db.flush()

    for pid in prog_ids_afetadas:
        p_afetada = db.query(ProgramacaoAssistencial).filter(ProgramacaoAssistencial.id == pid).first()
        if p_afetada:
            _recalcular_saldos_programacao(db, p_afetada)


@api_bp.route('/root/configuracao-global/coordenadores', methods=['GET'])
@requer_permissao('configuracao_global')
def listar_coordenadores_root():
    db = get_db()
    _obter_listas_autorizacao_ativas(db)

    rows = (
        db.query(CoordenadorSupervisor)
        .options(joinedload(CoordenadorSupervisor.usuario).joinedload(Usuario.colaborador))
        .filter(CoordenadorSupervisor.ativo.is_(True))
        .order_by(CoordenadorSupervisor.nome.asc())
        .all()
    )

    usuarios_ativos = (
        db.query(Usuario.id, Usuario.role, Colaborador.cracha, Colaborador.nome)
        .join(Colaborador, Usuario.colaborador_id == Colaborador.id)
        .filter(Usuario.ativo.is_(True))
        .order_by(Colaborador.nome.asc())
        .all()
    )

    return jsonify({
        'sucesso': True,
        'coordenadores': [
            {
                'id': r.id,
                'nome': r.nome,
                'cargo_funcao': r.cargo_funcao,
                'usuario_id': r.usuario_id,
                'usuario_vinculado_nome': (
                    f"{r.usuario.colaborador.cracha} - {r.usuario.colaborador.nome} ({r.usuario.role})"
                    if r.usuario and r.usuario.colaborador else None
                ),
                'atualizado_em': (r.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if r.atualizado_em else '--',
            }
            for r in rows
        ],
        'usuarios_sistema': [
            {
                'id': u.id,
                'label': f"{u.cracha} - {u.nome} ({u.role})",
                'role': u.role,
            }
            for u in usuarios_ativos
        ],
    }), 200


@api_bp.route('/root/configuracao-global/coordenadores', methods=['POST'])
@requer_permissao('configuracao_global')
def criar_coordenador_root():
    data = request.json or {}
    nome = _normalizar_nome_lista(data.get('nome'))
    cargo_funcao = str(data.get('cargo_funcao') or 'GER/COORD/SUP').strip()[:80] or 'GER/COORD/SUP'
    usuario_id_raw = data.get('usuario_id')
    usuario_id_val = int(usuario_id_raw) if usuario_id_raw not in (None, '', 0, '0') else None

    if len(nome) < 2:
        return jsonify({'sucesso': False, 'mensagem': 'Informe o nome completo do coordenador/supervisor.'}), 400

    db = get_db()
    try:
        existente = (
            db.query(CoordenadorSupervisor)
            .filter(func.lower(CoordenadorSupervisor.nome) == nome.lower())
            .first()
        )
        agora = datetime.now(timezone.utc)
        if existente:
            existente.nome = nome
            existente.cargo_funcao = cargo_funcao
            existente.usuario_id = usuario_id_val
            existente.ativo = True
            existente.atualizado_em = agora
            db.commit()
            return jsonify({'sucesso': True, 'mensagem': 'Responsável reativado e atualizado!'}), 200

        novo = CoordenadorSupervisor(
            nome=nome,
            cargo_funcao=cargo_funcao,
            usuario_id=usuario_id_val,
            ativo=True,
            criado_em=agora,
            atualizado_em=agora,
        )
        db.add(novo)
        db.commit()
        return jsonify({'sucesso': True, 'mensagem': 'Responsável cadastrado com sucesso!'}), 201
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao salvar: {str(e)}'}), 500


@api_bp.route('/root/configuracao-global/coordenadores/<int:coord_id>', methods=['PUT', 'DELETE'])
@requer_permissao('configuracao_global')
def gerenciar_coordenador_item_root(coord_id):
    db = get_db()
    item = db.query(CoordenadorSupervisor).filter(CoordenadorSupervisor.id == coord_id).first()
    if not item:
        return jsonify({'sucesso': False, 'mensagem': 'Registro não encontrado.'}), 404

    if request.method == 'DELETE':
        try:
            db.delete(item)
            db.commit()
            return jsonify({'sucesso': True, 'mensagem': 'Responsável excluído com sucesso!'}), 200
        except Exception as e:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': f'Erro ao excluir: {str(e)}'}), 500

    data = request.json or {}
    novo_nome = _normalizar_nome_lista(data.get('nome'))
    novo_cargo = str(data.get('cargo_funcao') or item.cargo_funcao or 'GER/COORD/SUP').strip()[:80]
    usuario_id_raw = data.get('usuario_id')
    usuario_id_val = int(usuario_id_raw) if usuario_id_raw not in (None, '', 0, '0') else None

    if len(novo_nome) < 2:
        return jsonify({'sucesso': False, 'mensagem': 'Informe um nome válido.'}), 400

    try:
        item.nome = novo_nome
        item.cargo_funcao = novo_cargo
        item.usuario_id = usuario_id_val
        item.atualizado_em = datetime.now(timezone.utc)
        db.commit()
        return jsonify({'sucesso': True, 'mensagem': 'Responsável atualizado com sucesso!'}), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao atualizar: {str(e)}'}), 500


@api_bp.route('/root/configuracao-global/leitos/upload', methods=['POST'])
@requer_permissao('configuracao_global')
def upload_planilha_leitos_root():
    arquivo = request.files.get('arquivo')
    if not arquivo or not arquivo.filename:
        return jsonify({'sucesso': False, 'mensagem': 'Selecione uma planilha (.xlsx, .xls ou .csv).'}), 400

    nome_arq = arquivo.filename.lower()
    try:
        import pandas as pd
        if nome_arq.endswith('.csv'):
            df = pd.read_csv(arquivo, sep=None, engine='python')
        elif nome_arq.endswith(('.xlsx', '.xls')):
            xls = pd.ExcelFile(arquivo)
            aba_alvo = 'Leitos por setor' if 'Leitos por setor' in xls.sheet_names else xls.sheet_names[0]
            df = pd.read_excel(xls, sheet_name=aba_alvo)
        else:
            return jsonify({'sucesso': False, 'mensagem': 'Formato não suportado. Use .xlsx, .xls ou .csv.'}), 400
    except Exception as e:
        return jsonify({'sucesso': False, 'mensagem': f'Falha ao ler planilha: {str(e)}'}), 400

    if df is None or df.empty:
        return jsonify({'sucesso': False, 'mensagem': 'A planilha enviada está vazia.'}), 400

    col_map = {_normalizar_texto_setor(c): c for c in df.columns}
    col_cc = col_map.get('CENTRO DE CUSTO') or col_map.get('COD CC') or col_map.get('CODIGO CC')
    col_setor = col_map.get('SETOR') or col_map.get('UNIDADE') or col_map.get('NOME UNIDADE')
    col_leitos = col_map.get('N° DE LEITOS') or col_map.get('Nº DE LEITOS') or col_map.get('NO DE LEITOS') or col_map.get('LEITOS')
    col_pcp = col_map.get('N° DE LEITOS PCP') or col_map.get('Nº DE LEITOS PCP') or col_map.get('LEITOS PCP')
    col_total = col_map.get('TOTAL DE LEITOS') or col_map.get('TOTAL LEITOS')

    if not col_setor or (not col_total and not col_leitos):
        return jsonify({
            'sucesso': False,
            'mensagem': 'Colunas obrigatórias não encontradas. Esperado: Setor e Total de leitos (ou Nº de leitos).'
        }), 400

    db = get_db()
    agora = datetime.now(timezone.utc)
    processados = 0

    try:
        for _, row in df.iterrows():
            setor_raw = str(row.get(col_setor) or '').replace('\xa0', ' ').strip()
            if not setor_raw or setor_raw.lower() == 'nan':
                continue

            cc_val = str(row.get(col_cc) or '').replace('.0', '').strip() if col_cc else ''
            if cc_val.lower() == 'nan':
                cc_val = ''

            def _to_int(v):
                if v is None or pd.isna(v):
                    return 0
                try:
                    return max(0, int(float(str(v).replace(',', '.').strip())))
                except Exception:
                    return 0

            qtd_l = _to_int(row.get(col_leitos)) if col_leitos else 0
            qtd_pcp = _to_int(row.get(col_pcp)) if col_pcp else 0
            tot_l = _to_int(row.get(col_total)) if col_total else (qtd_l + qtd_pcp)
            if not col_leitos and tot_l > 0:
                qtd_l = tot_l

            setor_norm = _normalizar_texto_setor(setor_raw)
            registro = (
                db.query(LeitoFisicoUnidade)
                .filter(
                    or_(
                        func.lower(LeitoFisicoUnidade.nome_setor) == setor_raw.lower(),
                        LeitoFisicoUnidade.setor_normalizado == setor_norm,
                    )
                )
                .first()
            )

            if not registro:
                registro = LeitoFisicoUnidade(
                    codigo_cc=cc_val or None,
                    nome_setor=setor_raw,
                    setor_normalizado=setor_norm,
                    qtd_leitos=qtd_l,
                    qtd_leitos_pcp=qtd_pcp,
                    total_leitos=tot_l,
                    atualizado_em=agora,
                )
                db.add(registro)
            else:
                if cc_val:
                    registro.codigo_cc = cc_val
                registro.setor_normalizado = setor_norm
                registro.qtd_leitos = qtd_l
                registro.qtd_leitos_pcp = qtd_pcp
                registro.total_leitos = tot_l
                registro.atualizado_em = agora

            processados += 1

        db.commit()
        return jsonify({
            'sucesso': True,
            'mensagem': f'Planilha importada com sucesso! {processados} unidade(s) atualizada(s).',
            'total_processados': processados,
        }), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao importar planilha: {str(e)}'}), 500
    





@api_bp.route('/root/configuracao-global/leitos', methods=['GET'])
@requer_permissao('configuracao_global')
def listar_leitos_fisicos_root():
    db = get_db()
    rows = (
        db.query(LeitoFisicoUnidade)
        .order_by(LeitoFisicoUnidade.nome_setor.asc())
        .all()
    )
    return jsonify({
        'sucesso': True,
        'leitos': [
            {
                'id': r.id,
                'codigo_cc': r.codigo_cc or '--',
                'nome_setor': r.nome_setor,
                'qtd_leitos': r.qtd_leitos,
                'qtd_leitos_pcp': r.qtd_leitos_pcp,
                'total_leitos': r.total_leitos,
                'atualizado_em': (r.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if r.atualizado_em else '--',
            }
            for r in rows
        ],
    }), 200

@api_bp.route('/root/configuracao-global/mapeamento-cc', methods=['GET'])
@requer_permissao('configuracao_global')
def listar_mapeamento_cc_mapa():
    """Retorna todas as unidades agrupadas por Complexo e Andar com o status da chavinha do Mapa Assistencial."""
    db = get_db()

    nomes_censo = {r[0] for r in db.query(CensoInternacaoUnidade.nome_unidade).all() if r[0]}
    nomes_prog = {r[0] for r in db.query(ProgramacaoAssistencial.nome_unidade).distinct().all() if r[0]}
    configs_rows = db.query(MapaAssistencialUnidadeConfig).all()
    configs_map = {c.nome_unidade: c for c in configs_rows}

    todos_nomes = sorted(nomes_censo | nomes_prog | set(configs_map.keys()))

    agora = datetime.now(timezone.utc)
    criou_novo = False
    for nome_un in todos_nomes:
        if nome_un not in configs_map:
            novo_cfg = MapaAssistencialUnidadeConfig(
                nome_unidade=nome_un,
                ativo_mapa=True,
                atualizado_em=agora,
            )
            db.add(novo_cfg)
            configs_map[nome_un] = novo_cfg
            criou_novo = True
    if criou_novo:
        db.commit()

    censo_qtd_map = dict(
        db.query(CensoInternacaoUnidade.nome_unidade, CensoInternacaoUnidade.qtd_internacao).all()
    )

    grupos = {}
    for nome_un in todos_nomes:
        meta = _classificar_unidade_predio(nome_un)
        cfg = configs_map[nome_un]
        chave_grupo = (meta['complexo'], meta['andar_cod'])
        grp = grupos.setdefault(chave_grupo, {
            'complexo': meta['complexo'],
            'complexo_label': meta['complexo_label'],
            'andar_cod': meta['andar_cod'],
            'andar_label': meta['andar_label'],
            'andar_ordem': meta['andar_ordem'],
            'unidades': [],
        })
        grp['unidades'].append({
            'nome_unidade': nome_un,
            'ativo_mapa': bool(cfg.ativo_mapa),
            'bloco_label': meta['bloco_label'],
            'qtd_internacao_atual': int(censo_qtd_map.get(nome_un, 0)),
            'atualizado_em': (
                (cfg.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M')
                if cfg.atualizado_em else '--'
            ),
        })

    ordem_comp = {'HB': 1, 'HCM': 2, 'OUTROS': 3}
    lista_grupos = sorted(
        grupos.values(),
        key=lambda g: (ordem_comp.get(g['complexo'], 9), -g['andar_ordem']),
    )

    total_ativas = sum(1 for c in configs_map.values() if c.ativo_mapa)

    return jsonify({
        'sucesso': True,
        'total_unidades': len(todos_nomes),
        'total_ativas': total_ativas,
        'total_inativas': len(todos_nomes) - total_ativas,
        'grupos': lista_grupos,
    }), 200


@api_bp.route('/root/configuracao-global/mapeamento-cc', methods=['PUT'])
@requer_permissao('configuracao_global')
def atualizar_mapeamento_cc_mapa():
    """Atualiza o status (ligado/desligado) de uma ou várias unidades no Mapa Assistencial."""
    data = request.json or {}
    itens = data.get('itens') or []
    if not isinstance(itens, list) or not itens:
        return jsonify({'sucesso': False, 'mensagem': 'Nenhuma alteração informada.'}), 400

    db = get_db()
    agora = datetime.now(timezone.utc)
    try:
        for item in itens:
            nome_un = str(item.get('nome_unidade') or '').strip()
            if not nome_un:
                continue
            ativo_val = bool(item.get('ativo_mapa'))

            cfg = (
                db.query(MapaAssistencialUnidadeConfig)
                .filter(MapaAssistencialUnidadeConfig.nome_unidade == nome_un)
                .first()
            )
            if not cfg:
                db.add(MapaAssistencialUnidadeConfig(
                    nome_unidade=nome_un,
                    ativo_mapa=ativo_val,
                    atualizado_em=agora,
                ))
            else:
                cfg.ativo_mapa = ativo_val
                cfg.atualizado_em = agora

        db.commit()
        return jsonify({
            'sucesso': True,
            'mensagem': 'Mapeamento do Mapa Assistencial atualizado com sucesso!',
        }), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao salvar mapeamento: {str(e)}'}), 500





def _gerar_codigo_conduta(nome: str) -> str:
    base = _remover_acentos_upper(nome)
    slug = re.sub(r'[^A-Z0-9]+', '_', base).strip('_')
    return (slug or 'CONDUTA')[:55]


def _garantir_e_listar_condutas_ativas(db) -> list[CondutaAssistencialCatalogo]:
    """Garante o seed inicial caso a tabela esteja vazia e retorna as condutas ativas ordenadas."""
    def _ativas():
        return (
            db.query(CondutaAssistencialCatalogo)
            .filter(CondutaAssistencialCatalogo.ativo.is_(True))
            .order_by(CondutaAssistencialCatalogo.ordem.asc(), CondutaAssistencialCatalogo.nome.asc())
            .all()
        )

    ativas = _ativas()
    if ativas:
        return ativas

    # Só confere o seed quando não há nenhuma ativa (caminho raro)
    total = db.query(func.count(CondutaAssistencialCatalogo.id)).scalar() or 0
    if total == 0:
        agora = datetime.now(timezone.utc)
        for cod, nome, comp, ord_num in CONDUTAS_SEED_INICIAL:
            db.add(CondutaAssistencialCatalogo(
                codigo=cod,
                nome=nome,
                tipo_complemento=comp,
                ordem=ord_num,
                ativo=True,
                criado_em=agora,
                atualizado_em=agora,
            ))
        db.commit()
        return _ativas()
    return ativas


def _serializar_conduta_assistencial(reg) -> dict | None:
    if not reg:
        return None
    ocorrencias_lista = []
    if reg.ocorrencia_ausencia:
        ocorrencias_lista.append('Ausência')
    if reg.ocorrencia_cancelamento_emprestimo:
        ocorrencias_lista.append('Cancelamento de empréstimo')

    resumo_texto = reg.conduta_label
    if reg.conduta_detalhe:
        resumo_texto = f"{reg.conduta_label} ({reg.conduta_detalhe})"

    autor_nome = (
        reg.registrado_por.colaborador.nome
        if reg.registrado_por and reg.registrado_por.colaborador else 'Administrador'
    )
    dt_fmt = (reg.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if reg.atualizado_em else '--'

    return {
        'id': reg.id,
        'ocorrencia_ausencia': bool(reg.ocorrencia_ausencia),
        'ocorrencia_cancelamento_emprestimo': bool(reg.ocorrencia_cancelamento_emprestimo),
        'ocorrencias_lista': ocorrencias_lista,
        'conduta_tipo': reg.conduta_tipo,
        'conduta_label': reg.conduta_label,
        'conduta_detalhe': reg.conduta_detalhe or '',
        'resumo_completo': resumo_texto,
        'registrado_por': autor_nome,
        'atualizado_em': dt_fmt,
    }


@api_bp.route('/root/configuracao-global/condutas', methods=['GET'])
@requer_permissao('configuracao_global', 'mapa_registrar_ocorrencia')
def listar_condutas_catalogo_root():
    db = get_db()
    try:
        rows = _garantir_e_listar_condutas_ativas(db)
        return jsonify({
            'sucesso': True,
            'condutas': [
                {
                    'id': r.id,
                    'codigo': r.codigo,
                    'nome': r.nome,
                    'tipo_complemento': r.tipo_complemento,
                    'ordem': r.ordem,
                    'atualizado_em': (r.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if r.atualizado_em else '--',
                }
                for r in rows
            ],
        }), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao consultar tabela de condutas: {str(e)}'}), 500


@api_bp.route('/root/configuracao-global/condutas', methods=['POST'])
@requer_permissao('configuracao_global')
def criar_conduta_catalogo_root():
    data = request.json or {}
    nome = str(data.get('nome') or '').strip()[:120]
    tipo_comp = str(data.get('tipo_complemento') or 'NENHUM').strip().upper()

    if len(nome) < 2:
        return jsonify({'sucesso': False, 'mensagem': 'Informe o nome da conduta (mínimo 2 caracteres).'}), 400
    if tipo_comp not in ('NENHUM', 'SETORES_ORIGEM', 'TEXTO_LIVRE'):
        tipo_comp = 'NENHUM'

    db = get_db()
    try:
        existente = (
            db.query(CondutaAssistencialCatalogo)
            .filter(func.lower(CondutaAssistencialCatalogo.nome) == nome.lower())
            .first()
        )
        agora = datetime.now(timezone.utc)
        if existente:
            existente.nome = nome
            existente.tipo_complemento = tipo_comp
            existente.ativo = True
            existente.atualizado_em = agora
            db.commit()
            return jsonify({'sucesso': True, 'mensagem': 'Conduta reativada e atualizada com sucesso!'}), 200

        base_cod = _gerar_codigo_conduta(nome)
        cod_final = base_cod
        sufixo = 2
        while db.query(CondutaAssistencialCatalogo.id).filter(CondutaAssistencialCatalogo.codigo == cod_final).first():
            cod_final = f"{base_cod[:50]}_{sufixo}"
            sufixo += 1

        max_ordem = db.query(func.max(CondutaAssistencialCatalogo.ordem)).scalar() or 0
        nova = CondutaAssistencialCatalogo(
            codigo=cod_final,
            nome=nome,
            tipo_complemento=tipo_comp,
            ordem=int(max_ordem) + 1,
            ativo=True,
            criado_em=agora,
            atualizado_em=agora,
        )
        db.add(nova)
        db.commit()
        return jsonify({'sucesso': True, 'mensagem': 'Conduta cadastrada com sucesso!'}), 201
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao cadastrar conduta: {str(e)}'}), 500


@api_bp.route('/root/configuracao-global/condutas/<int:conduta_id>', methods=['PUT', 'DELETE'])
@requer_permissao('configuracao_global')
def gerenciar_conduta_catalogo_item_root(conduta_id):
    db = get_db()
    item = db.query(CondutaAssistencialCatalogo).filter(CondutaAssistencialCatalogo.id == conduta_id).first()
    if not item:
        return jsonify({'sucesso': False, 'mensagem': 'Conduta não encontrada.'}), 404

    if request.method == 'DELETE':
        try:
            db.delete(item)
            db.commit()
            return jsonify({'sucesso': True, 'mensagem': 'Conduta excluída com sucesso!'}), 200
        except Exception as e:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': f'Erro ao excluir conduta: {str(e)}'}), 500

    data = request.json or {}
    novo_nome = str(data.get('nome') or '').strip()[:120]
    novo_comp = str(data.get('tipo_complemento') or item.tipo_complemento or 'NENHUM').strip().upper()
    if len(novo_nome) < 2:
        return jsonify({'sucesso': False, 'mensagem': 'Informe um nome válido.'}), 400
    if novo_comp not in ('NENHUM', 'SETORES_ORIGEM', 'TEXTO_LIVRE'):
        novo_comp = 'NENHUM'

    duplicado = (
        db.query(CondutaAssistencialCatalogo.id)
        .filter(
            func.lower(CondutaAssistencialCatalogo.nome) == novo_nome.lower(),
            CondutaAssistencialCatalogo.id != conduta_id,
        )
        .first()
    )
    if duplicado:
        return jsonify({'sucesso': False, 'mensagem': 'Já existe outra conduta com esse nome.'}), 409

    try:
        item.nome = novo_nome
        item.tipo_complemento = novo_comp
        item.atualizado_em = datetime.now(timezone.utc)
        db.commit()
        return jsonify({'sucesso': True, 'mensagem': 'Conduta atualizada com sucesso!'}), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao atualizar conduta: {str(e)}'}), 500




AGRUPAMENTOS_SEED_INICIAL = [
    ('UTI', 'UTI', 'HB-7º UTI GERAL I', 1),
    ('UTI', 'UTI', 'HB-7º UTI GERAL II', 2),
    ('UTI', 'UTI', 'HB-7º UTI NEURO BL B', 3),
    ('UTI', 'UTI', 'HB-7º UTI CONV BL C', 4),
    ('UTI', 'UTI', 'HB-5º ANDAR BLA UTI GERAL IV', 5),
    ('UTI', 'UTI', 'HB-4º UNIDADE INTENSIVA', 6),
    ('UTI', 'UTI', 'HB-7º CARDIOINTENSIVISMO', 7),
    ('UTI', 'UTI', 'HB-1º UTI CIRURGICA BLOCO D', 8),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-2º ENFERMARIA DIP SUS', 1),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-3º BLOCO D - TRANSPLANTE', 2),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-3º ENFERMARIA SUS BL A', 3),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-3º ENF BL B TRAUMA', 4),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-3º ENF BL B ORTOPEDIA', 5),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-4º ENFERMARIA SUS', 6),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-4º ENFERMARIA GERIATRIA SUS', 7),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-4º ONCO/HEMATOLOGIA', 8),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-5º AND BL A', 9),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-6º ANDAR ENFERMARIA BL A', 10),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB AVC', 11),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-6º TCTH INTERNADO', 12),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-6º ENFERMARIA BL B', 13),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-SS-EMERG. ENFERMARIA SUS', 14),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-8º BLOCO A-ONCO CIRURGICA', 15),
    ('ENFERMARIA_SUS', 'Enfermaria SUS', 'HB-8º BLOCO A - ONCO CLINICA', 16),
    ('ENFERMARIA_COV', 'Enfermaria COV', 'HB-3º ENFERMARIA BL C', 1),
    ('ENFERMARIA_COV', 'Enfermaria COV', 'HB-5º ENFERMARIA BL C', 2),
    ('ENFERMARIA_COV', 'Enfermaria COV', 'HB-4º ENFERMARIA BL D', 3),
    ('ENFERMARIA_COV', 'Enfermaria COV', 'HB-6º ENFERMARIA BL C', 4),
    ('ENFERMARIA_COV', 'Enfermaria COV', 'HB-8º ENFERMARIA BL C', 5),
    ('ENFERMARIA_COV', 'Enfermaria COV', 'HB-8º ENFERMARIA BL D', 6),
]



def _garantir_e_listar_agrupamentos_mapa(db) -> list[AgrupamentoAssistencialUnidade]:
    rows = (
        db.query(AgrupamentoAssistencialUnidade)
        .order_by(AgrupamentoAssistencialUnidade.ordem.asc(), AgrupamentoAssistencialUnidade.nome_unidade.asc())
        .all()
    )
    if rows:
        return rows

    agora = datetime.now(timezone.utc)
    for g_cod, g_lbl, nome_un, ord_num in AGRUPAMENTOS_SEED_INICIAL:
        db.add(AgrupamentoAssistencialUnidade(
            nome_unidade=nome_un,
            grupo_codigo=g_cod,
            grupo_label=g_lbl,
            ordem=ord_num,
            atualizado_em=agora,
        ))
    db.commit()
    return (
        db.query(AgrupamentoAssistencialUnidade)
        .order_by(AgrupamentoAssistencialUnidade.ordem.asc(), AgrupamentoAssistencialUnidade.nome_unidade.asc())
        .all()
    )


@api_bp.route('/mapa-assistencial/agrupamentos', methods=['GET'])
def listar_agrupamentos_mapa_assistencial():
    """Retorna os grupos Kanban configurados e a lista completa de unidades (acessível por ROOT e GESTOR)."""
    if not session.get('usuario_id'):
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    try:
        rows = _garantir_e_listar_agrupamentos_mapa(db)
        nomes_censo = {r[0] for r in db.query(CensoInternacaoUnidade.nome_unidade).all() if r[0]}
        nomes_prog = {r[0] for r in db.query(ProgramacaoAssistencial.nome_unidade).distinct().all() if r[0]}
        todas_unidades = sorted(nomes_censo | nomes_prog | {r.nome_unidade for r in rows})

        grupos_map = {
            'UTI': {'codigo': 'UTI', 'label': 'UTI', 'unidades': []},
            'ENFERMARIA_SUS': {'codigo': 'ENFERMARIA_SUS', 'label': 'Enfermaria SUS', 'unidades': []},
            'ENFERMARIA_COV': {'codigo': 'ENFERMARIA_COV', 'label': 'Enfermaria COV', 'unidades': []},
        }

        alocadas = set()
        for r in rows:
            grp = grupos_map.setdefault(r.grupo_codigo, {
                'codigo': r.grupo_codigo,
                'label': r.grupo_label,
                'unidades': [],
            })
            grp['unidades'].append(r.nome_unidade)
            alocadas.add(r.nome_unidade)

        nao_agrupadas = [u for u in todas_unidades if u not in alocadas]

        return jsonify({
            'sucesso': True,
            'grupos': list(grupos_map.values()),
            'nao_agrupadas': nao_agrupadas,
            'todas_unidades': todas_unidades,
        }), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao carregar agrupamentos: {str(e)}'}), 500


@api_bp.route('/root/configuracao-global/agrupamentos-kanban', methods=['PUT'])
@requer_permissao('configuracao_global')
def salvar_agrupamentos_kanban_root():
    """Persiste o estado completo das colunas do Kanban (arrastar e soltar unidades entre grupos)."""
    data = request.json or {}
    grupos = data.get('grupos') or []
    if not isinstance(grupos, list):
        return jsonify({'sucesso': False, 'mensagem': 'Payload inválido.'}), 400

    db = get_db()
    agora = datetime.now(timezone.utc)
    try:
        db.query(AgrupamentoAssistencialUnidade).delete(synchronize_session=False)
        vistos = set()

        for grp in grupos:
            g_cod = re.sub(r'[^A-Z0-9_]+', '_', _remover_acentos_upper(grp.get('codigo') or grp.get('label') or '')).strip('_')[:50]
            g_lbl = str(grp.get('label') or '').strip()[:80]
            unidades_grp = grp.get('unidades') or []
            if not g_cod or not g_lbl:
                continue

            for idx, nome_un in enumerate(unidades_grp, start=1):
                un_limpa = str(nome_un or '').strip()
                if not un_limpa or un_limpa in vistos:
                    continue
                vistos.add(un_limpa)
                db.add(AgrupamentoAssistencialUnidade(
                    nome_unidade=un_limpa,
                    grupo_codigo=g_cod,
                    grupo_label=g_lbl,
                    ordem=idx,
                    atualizado_em=agora,
                ))

        db.commit()
        return jsonify({
            'sucesso': True,
            'mensagem': 'Agrupamentos do Kanban salvos e sincronizados com o Mapa Assistencial!',
        }), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao salvar Kanban: {str(e)}'}), 500    

# ==============================================================================
# FILA DE SOLICITAÇÕES DE HORA EXTRA (PERFIL ROOT / COORDENAÇÃO / PLANTÃO ADM)
# ==============================================================================
@api_bp.route('/root/solicitacoes-hora-extra', methods=['GET'])
@requer_permissao('solicitacoes_he_aprovar')
def listar_solicitacoes_hora_extra_root():
    id_user = session.get('usuario_id')
    db = get_db()
    status_filtro = str(request.args.get('status') or 'PENDENTE').strip().upper()
    uid_atual = int(id_user)

    SolicitanteUser = aliased(Usuario)
    SolicitanteColab = aliased(Colaborador)
    RespUser = aliased(Usuario)
    RespColab = aliased(Colaborador)

    rows = (
        db.query(
            SolicitacaoHoraExtra,
            SolicitanteColab.nome.label('solicitante_nome'),
            SolicitanteColab.cracha.label('solicitante_cracha'),
            RespColab.nome.label('respondido_por_nome'),
        )
        .outerjoin(SolicitanteUser, SolicitacaoHoraExtra.solicitante_usuario_id == SolicitanteUser.id)
        .outerjoin(SolicitanteColab, SolicitanteUser.colaborador_id == SolicitanteColab.id)
        .outerjoin(RespUser, SolicitacaoHoraExtra.respondido_por_id == RespUser.id)
        .outerjoin(RespColab, RespUser.colaborador_id == RespColab.id)
        .filter(SolicitacaoHoraExtra.aprovador_usuario_id == uid_atual)
        .order_by(SolicitacaoHoraExtra.criado_em.desc())
        .limit(200)
        .all()
    )

    minhas_sols = (
        db.query(SolicitacaoHoraExtra)
        .filter(SolicitacaoHoraExtra.aprovador_usuario_id == uid_atual)
        .all()
    )
    horas_pendentes = 0
    horas_aprovadas = 0
    horas_recusadas = 0

    for s_all in minhas_sols:
        itens_all = _normalizar_itens_solicitacao_he(s_all)
        for it in itens_all:
            if it['status'] == 'APROVADA':
                horas_aprovadas += 1
            elif it['status'] == 'RECUSADA':
                horas_recusadas += 1
            else:
                horas_pendentes += 1

    itens = []
    for sol, sol_nome, sol_cracha, resp_nome in rows:
        justs = _normalizar_itens_solicitacao_he(sol)
        qtd_pend_card = sum(1 for j in justs if j['status'] == 'PENDENTE')
        qtd_aprov_card = sum(1 for j in justs if j['status'] == 'APROVADA')
        qtd_rec_card = sum(1 for j in justs if j['status'] == 'RECUSADA')

        if status_filtro == 'PENDENTE' and qtd_pend_card == 0:
            continue
        if status_filtro == 'APROVADA' and qtd_aprov_card == 0:
            continue
        if status_filtro == 'RECUSADA' and qtd_rec_card == 0:
            continue

        itens.append({
            'id': sol.id,
            'programacao_id': sol.programacao_id,
            'nome_unidade': sol.nome_unidade,
            'data_br': sol.data_programacao.strftime('%d/%m/%Y') if sol.data_programacao else '--',
            'turno': sol.turno,
            'solicitante_nome': sol_nome or 'Gestor',
            'solicitante_cracha': sol_cracha or '--',
            'grupo_aprovador': sol.grupo_aprovador,
            'grupo_label': 'Plantão Administrativo' if sol.grupo_aprovador == 'PLANTAO_ADM' else ('Administrador' if sol.grupo_aprovador == 'ROOT' else 'GER/COORD/SUP'),
            'aprovador_nome': sol.aprovador_nome,
            'aprovador_usuario_id': sol.aprovador_usuario_id,
            'direcionada_a_mim': True,
            'qtd_horas_extras': len(justs),
            'qtd_pendentes_item': qtd_pend_card,
            'qtd_aprovadas_item': qtd_aprov_card,
            'qtd_recusadas_item': qtd_rec_card,
            'justificativas': justs,
            'status': sol.status,
            'motivo_resposta': sol.motivo_resposta or '',
            'respondido_por': resp_nome,
            'respondido_em': (sol.respondido_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if sol.respondido_em else None,
            'criado_em': (sol.criado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if sol.criado_em else '--',
        })

    return jsonify({
        'sucesso': True,
        'solicitacoes': itens,
        'resumo': {
            'pendentes': horas_pendentes,
            'aprovadas': horas_aprovadas,
            'recusadas': horas_recusadas,
            'minhas_pendentes': horas_pendentes,
        }
    }), 200



@api_bp.route('/root/solicitacoes-hora-extra/<int:sol_id>/responder', methods=['PUT'])
@requer_permissao('solicitacoes_he_aprovar')
def responder_solicitacao_hora_extra_root(sol_id):
    id_user = session.get('usuario_id')
    data = request.json or {}
    decisao = str(data.get('decisao') or '').strip().upper()
    motivo = str(data.get('motivo') or '').strip() or None
    item_numero_raw = data.get('item_numero')
    item_numero = str(item_numero_raw).strip() if item_numero_raw not in (None, '') else None

    conduta_recusa = str(data.get('conduta_recusa') or '').strip().upper()
    unidade_origem_rem = str(data.get('unidade_origem_remanejamento') or '').strip()

    if decisao not in ('APROVADA', 'RECUSADA'):
        return jsonify({'sucesso': False, 'mensagem': 'Decisão inválida. Escolha APROVADA ou RECUSADA.'}), 400

    if decisao == 'RECUSADA':
        if conduta_recusa not in ('REDIVIDIR_SETOR', 'REMANEJAMENTO_SETORES'):
            return jsonify({
                'sucesso': False,
                'mensagem': 'Ao recusar a Hora Extra, selecione: Redividir setor ou Remanejamento entre setores.'
            }), 400
        if conduta_recusa == 'REMANEJAMENTO_SETORES' and not unidade_origem_rem:
            return jsonify({
                'sucesso': False,
                'mensagem': 'Informe o Centro de Custo / Unidade de onde o colaborador será remanejado.'
            }), 400

    db = get_db()
    try:
        sol = (
            db.query(SolicitacaoHoraExtra)
            .filter(SolicitacaoHoraExtra.id == sol_id)
            .with_for_update()
            .first()
        )
        if not sol:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Solicitação não encontrada.'}), 404

        if decisao == 'RECUSADA' and conduta_recusa == 'REMANEJAMENTO_SETORES':
            if unidade_origem_rem == sol.nome_unidade:
                db.rollback()
                return jsonify({
                    'sucesso': False,
                    'mensagem': 'O setor de origem do remanejamento não pode ser igual à unidade solicitante.'
                }), 400

        agora_utc = datetime.now(timezone.utc)
        dt_br_fmt = (agora_utc - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M')
        autor_nome = session.get('usuario_nome') or 'Administrador'

        itens = _normalizar_itens_solicitacao_he(sol)
        encontrou_alvo = False
        qtd_recusada_agora = 0

        texto_conduta_parecer = ''
        if decisao == 'RECUSADA':
            if conduta_recusa == 'REDIVIDIR_SETOR':
                texto_conduta_parecer = 'Hora Extra Recusada • Redividir equipe no setor'
            else:
                texto_conduta_parecer = f'Hora Extra Recusada • Remanejar colaborador de: {unidade_origem_rem}'

        parecer_completo = ' • '.join(p for p in [texto_conduta_parecer, motivo] if p)

        for it in itens:
            num_item = str(it['numero']).strip()
            if item_numero is not None:
                if num_item == item_numero or num_item.zfill(2) == item_numero.zfill(2):
                    if it['status'] == 'PENDENTE' and decisao == 'RECUSADA':
                        qtd_recusada_agora += 1
                    it['status'] = decisao
                    it['motivo_resposta'] = parecer_completo
                    it['conduta_recusa'] = conduta_recusa if decisao == 'RECUSADA' else ''
                    it['unidade_origem_remanejamento'] = unidade_origem_rem if (decisao == 'RECUSADA' and conduta_recusa == 'REMANEJAMENTO_SETORES') else ''
                    it['respondido_por'] = autor_nome
                    it['respondido_em'] = dt_br_fmt
                    encontrou_alvo = True
            else:
                if it['status'] == 'PENDENTE':
                    if decisao == 'RECUSADA':
                        qtd_recusada_agora += 1
                    it['status'] = decisao
                    it['motivo_resposta'] = parecer_completo
                    it['conduta_recusa'] = conduta_recusa if decisao == 'RECUSADA' else ''
                    it['unidade_origem_remanejamento'] = unidade_origem_rem if (decisao == 'RECUSADA' and conduta_recusa == 'REMANEJAMENTO_SETORES') else ''
                    it['respondido_por'] = autor_nome
                    it['respondido_em'] = dt_br_fmt
                    encontrou_alvo = True

        if item_numero is not None and not encontrou_alvo:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': f'Solicitação HE {item_numero} não encontrada.'}), 404

        if decisao == 'RECUSADA' and conduta_recusa == 'REMANEJAMENTO_SETORES' and qtd_recusada_agora > 0:
            prog_destino = (
                db.query(ProgramacaoAssistencial)
                .filter(ProgramacaoAssistencial.id == sol.programacao_id)
                .with_for_update()
                .first()
            )
            if not prog_destino:
                prog_destino = (
                    db.query(ProgramacaoAssistencial)
                    .filter(
                        ProgramacaoAssistencial.nome_unidade == sol.nome_unidade,
                        ProgramacaoAssistencial.data_programacao == sol.data_programacao,
                        ProgramacaoAssistencial.turno == sol.turno,
                    )
                    .with_for_update()
                    .first()
                )

            if prog_destino:
                just_rem = f"Recusa HE ({sol.nome_unidade}) • Remanejado de: {unidade_origem_rem}"
                db.add(RemanejamentoAssistencial(
                    programacao_id=prog_destino.id,
                    origem_programacao_id=None,
                    tipo='RECEBIMENTO',
                    quantidade=qtd_recusada_agora,
                    unidade_contraparte=unidade_origem_rem,
                    justificativa=just_rem,
                ))
                db.flush()

                prog_cedente = _obter_ou_criar_rascunho_contraparte(
                    db=db,
                    nome_unidade_contra=unidade_origem_rem,
                    data_prog=prog_destino.data_programacao,
                    turno=prog_destino.turno,
                    usuario_id=int(id_user),
                    agora_utc=agora_utc,
                )
                db.add(RemanejamentoAssistencial(
                    programacao_id=prog_cedente.id,
                    origem_programacao_id=prog_destino.id,
                    tipo='EMPRESTIMO',
                    quantidade=qtd_recusada_agora,
                    unidade_contraparte=prog_destino.nome_unidade,
                    justificativa=just_rem,
                ))
                db.flush()

                _recalcular_saldos_programacao(db, prog_destino)
                _recalcular_saldos_programacao(db, prog_cedente)

        sol.justificativas_json = json.dumps(itens, ensure_ascii=False)

        if any(it['status'] == 'PENDENTE' for it in itens):
            sol.status = 'PENDENTE'
        elif all(it['status'] == 'RECUSADA' for it in itens):
            sol.status = 'RECUSADA'
        else:
            sol.status = 'APROVADA'

        sol.motivo_resposta = parecer_completo or None
        sol.respondido_por_id = int(id_user)
        sol.respondido_em = agora_utc
        sol.atualizado_em = agora_utc

        db.commit()
        alvo_txt = f"Solicitação HE {item_numero.zfill(2)}" if item_numero is not None else "Todas as solicitações pendentes"
        extra_rem = (
            f" Debitado -{qtd_recusada_agora} colab. de {unidade_origem_rem} e creditado em {sol.nome_unidade}."
            if (decisao == 'RECUSADA' and conduta_recusa == 'REMANEJAMENTO_SETORES' and qtd_recusada_agora > 0)
            else ""
        )
        return jsonify({
            'sucesso': True,
            'mensagem': f'{alvo_txt} ({sol.nome_unidade}) marcada como {decisao}!{extra_rem}'
        }), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao responder solicitação: {str(e)}'}), 500


@api_bp.route('/aprovadores-hora-extra', methods=['GET'])
def listar_aprovadores_hora_extra():
    if not session.get('usuario_id'):
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    garantir_perfis_sistema(db)

    rows = (
        db.query(
            Usuario.id,
            Usuario.role,
            Colaborador.cracha,
            Colaborador.nome,
            PerfilAcesso.nome.label('perfil_nome'),
        )
        .join(Colaborador, Usuario.colaborador_id == Colaborador.id)
        .outerjoin(PerfilAcesso, Usuario.perfil_id == PerfilAcesso.id)
        .outerjoin(
            PerfilPermissao,
            (PerfilPermissao.perfil_id == PerfilAcesso.id)
            & (PerfilPermissao.permissao_codigo == 'solicitacoes_he_aprovar'),
        )
        .filter(
            Usuario.ativo.is_(True),
            Colaborador.ativo.is_(True),
            or_(
                Usuario.role == 'ROOT',
                PerfilAcesso.is_superadmin.is_(True),
                PerfilPermissao.permissao_codigo == 'solicitacoes_he_aprovar',
            ),
        )
        .distinct()
        .order_by(Colaborador.nome.asc())
        .all()
    )

    return jsonify({
        'sucesso': True,
        'aprovadores': [
            {
                'usuario_id': r.id,
                'cracha': r.cracha,
                'nome': r.nome,
                'role': r.role,
                'label': f"{r.cracha} — {r.nome}" + (f" ({r.perfil_nome})" if r.perfil_nome else ""),
            }
            for r in rows
        ],
    }), 200        
    
@api_bp.route('/root/mapa-assistencial/ocorrencia-conduta', methods=['POST'])
@requer_permissao('mapa_registrar_ocorrencia')
def salvar_ocorrencia_conduta_mapa():
    id_user = session.get('usuario_id')
    data = request.json or {}
    nome_unidade = str(data.get('nome_unidade') or '').strip()
    data_str = str(data.get('data_programacao') or '').strip()
    turno = str(data.get('turno') or '').strip().upper()
    categoria = str(data.get('categoria_ocorrencia') or 'ADMINISTRATIVA').strip().upper()

    if not nome_unidade or not data_str or turno not in ('DIURNO', 'NOTURNO'):
        return jsonify({'sucesso': False, 'mensagem': 'Unidade, data e turno são obrigatórios.'}), 400

    try:
        data_prog = datetime.strptime(data_str, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'sucesso': False, 'mensagem': 'Data inválida.'}), 400

    db = get_db()
    try:
        _garantir_tabela_ocorrencia_conduta(db)
        db.execute(text("""
            ALTER TABLE ocorrencias_condutas_assistenciais
            DROP CONSTRAINT IF EXISTS uq_ocorr_conduta_unidade_data_turno
        """))
        db.execute(text("""
            ALTER TABLE ocorrencias_condutas_assistenciais
            ADD COLUMN IF NOT EXISTS categoria_ocorrencia VARCHAR(20) NOT NULL DEFAULT 'ADMINISTRATIVA'
        """))
        db.execute(text("""
            ALTER TABLE ocorrencias_condutas_assistenciais
            ADD COLUMN IF NOT EXISTS relato_assistencial TEXT NULL
        """))

        agora_utc = datetime.now(timezone.utc)
        dt_fmt = (agora_utc - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M')
        autor_nome = session.get('usuario_nome') or 'Administrador'

        if categoria == 'ASSISTENCIAL':
            relato = str(data.get('relato_assistencial') or '').strip()
            if len(relato) < 3:
                db.rollback()
                return jsonify({'sucesso': False, 'mensagem': 'Descreva a ocorrência assistencial do Centro de Custo.'}), 400

            db.execute(text("""
                INSERT INTO ocorrencias_condutas_assistenciais (
                    nome_unidade, data_programacao, turno,
                    categoria_ocorrencia, relato_assistencial,
                    ocorrencia_ausencia, ocorrencia_cancelamento_emprestimo,
                    conduta_tipo, conduta_label, conduta_detalhe,
                    registrado_por_id, criado_em, atualizado_em
                ) VALUES (
                    :nome_unidade, :data_programacao, :turno,
                    'ASSISTENCIAL', :relato,
                    FALSE, FALSE,
                    'OCORRENCIA_ASSISTENCIAL', 'Ocorrência Assistencial', :relato,
                    :registrado_por_id, :agora, :agora
                )
            """), {
                'nome_unidade': nome_unidade,
                'data_programacao': data_prog,
                'turno': turno,
                'relato': relato,
                'registrado_por_id': int(id_user),
                'agora': agora_utc,
            })
            db.commit()

            return jsonify({
                'sucesso': True,
                'mensagem': 'Ocorrência assistencial registrada com sucesso!',
                'registro': {
                    'categoria_ocorrencia': 'ASSISTENCIAL',
                    'relato_assistencial': relato,
                    'resumo_completo': f"Ocorrência Assistencial: {relato}",
                    'registrado_por': autor_nome,
                    'atualizado_em': dt_fmt,
                },
            }), 201

        ocorr_ausencia = bool(data.get('ocorrencia_ausencia'))
        ocorr_canc_emp = bool(data.get('ocorrencia_cancelamento_emprestimo'))
        conduta_tipo = str(data.get('conduta_tipo') or '').strip().upper()
        setores_origem = data.get('setores_origem') or []
        outros_texto = str(data.get('outros_texto') or '').strip()

        if not ocorr_ausencia and not ocorr_canc_emp:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Marque pelo menos uma ocorrência.'}), 400

        catalogo_map = {c.codigo: c for c in _garantir_e_listar_condutas_ativas(db)}
        conduta_obj = catalogo_map.get(conduta_tipo)
        if not conduta_obj:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': 'Selecione uma conduta válida.'}), 400

        conduta_label = conduta_obj.nome
        conduta_detalhe = None

        if conduta_obj.tipo_complemento == 'SETORES_ORIGEM':
            setores_limpos = [str(s).strip() for s in setores_origem if str(s).strip()]
            if not setores_limpos:
                db.rollback()
                return jsonify({'sucesso': False, 'mensagem': 'Selecione pelo menos um setor de origem.'}), 400
            conduta_detalhe = f"Origem: {', '.join(setores_limpos)}"
        elif conduta_obj.tipo_complemento == 'TEXTO_LIVRE':
            if len(outros_texto) < 3:
                db.rollback()
                return jsonify({'sucesso': False, 'mensagem': 'Descreva a conduta aplicada.'}), 400
            conduta_detalhe = outros_texto

        # EFETIVAÇÃO DO CANCELAMENTO DE EMPRÉSTIMO (PARTIDA DOBRADA)
        eh_cancelamento_emp = ocorr_canc_emp or ('CANCELAMENTO' in conduta_tipo and 'EMPRESTIMO' in conduta_tipo)
        qtd_remanejamentos_cancelados = 0
        unidades_estornadas = []

        if eh_cancelamento_emp:
            prog_alvo = (
                db.query(ProgramacaoAssistencial)
                .filter(
                    ProgramacaoAssistencial.nome_unidade == nome_unidade,
                    ProgramacaoAssistencial.data_programacao == data_prog,
                    ProgramacaoAssistencial.turno == turno,
                )
                .with_for_update()
                .first()
            )

            if not prog_alvo:
                db.rollback()
                return jsonify({
                    'sucesso': False,
                    'mensagem': f'Nenhum empréstimo ou recebimento ativo encontrado para {nome_unidade} em {data_prog.strftime("%d/%m/%Y")} ({turno}).'
                }), 400

            rems_unidade = (
                db.query(RemanejamentoAssistencial)
                .filter(RemanejamentoAssistencial.programacao_id == prog_alvo.id)
                .all()
            )

            if not rems_unidade:
                db.rollback()
                return jsonify({
                    'sucesso': False,
                    'mensagem': f'Não há empréstimos ou recebimentos ativos para cancelar em {nome_unidade} neste turno.'
                }), 400

            progs_afetadas_ids = {prog_alvo.id}
            contrapartes_nomes = set()

            for rem in rems_unidade:
                qtd_remanejamentos_cancelados += int(rem.quantidade or 1)
                if rem.unidade_contraparte:
                    contrapartes_nomes.add(rem.unidade_contraparte)
                    unidades_estornadas.append(f"{rem.unidade_contraparte} ({rem.quantidade} colab.)")
                if rem.origem_programacao_id:
                    progs_afetadas_ids.add(rem.origem_programacao_id)

            db.query(RemanejamentoAssistencial).filter(
                RemanejamentoAssistencial.programacao_id == prog_alvo.id
            ).delete(synchronize_session=False)

            db.query(RemanejamentoAssistencial).filter(
                RemanejamentoAssistencial.origem_programacao_id == prog_alvo.id
            ).delete(synchronize_session=False)

            if contrapartes_nomes:
                progs_contra = (
                    db.query(ProgramacaoAssistencial)
                    .filter(
                        ProgramacaoAssistencial.nome_unidade.in_(list(contrapartes_nomes)),
                        ProgramacaoAssistencial.data_programacao == data_prog,
                        ProgramacaoAssistencial.turno == turno,
                    )
                    .with_for_update()
                    .all()
                )
                for pc in progs_contra:
                    progs_afetadas_ids.add(pc.id)
                    db.query(RemanejamentoAssistencial).filter(
                        RemanejamentoAssistencial.programacao_id == pc.id,
                        RemanejamentoAssistencial.unidade_contraparte == nome_unidade,
                    ).delete(synchronize_session=False)

            db.flush()

            for pid in progs_afetadas_ids:
                p_rec = db.query(ProgramacaoAssistencial).filter(ProgramacaoAssistencial.id == pid).first()
                if p_rec:
                    _recalcular_saldos_programacao(db, p_rec)

            detalhe_estorno = f"Estorno automático de {qtd_remanejamentos_cancelados} colab. com {', '.join(unidades_estornadas)}"
            conduta_detalhe = f"{conduta_detalhe} • {detalhe_estorno}" if conduta_detalhe else detalhe_estorno

        db.execute(text("""
            INSERT INTO ocorrencias_condutas_assistenciais (
                nome_unidade, data_programacao, turno,
                categoria_ocorrencia, relato_assistencial,
                ocorrencia_ausencia, ocorrencia_cancelamento_emprestimo,
                conduta_tipo, conduta_label, conduta_detalhe,
                registrado_por_id, criado_em, atualizado_em
            ) VALUES (
                :nome_unidade, :data_programacao, :turno,
                'ADMINISTRATIVA', NULL,
                :ocorr_ausencia, :ocorr_canc_emp,
                :conduta_tipo, :conduta_label, :conduta_detalhe,
                :registrado_por_id, :agora, :agora
            )
        """), {
            'nome_unidade': nome_unidade,
            'data_programacao': data_prog,
            'turno': turno,
            'ocorr_ausencia': ocorr_ausencia,
            'ocorr_canc_emp': ocorr_canc_emp,
            'conduta_tipo': conduta_obj.codigo,
            'conduta_label': conduta_label,
            'conduta_detalhe': conduta_detalhe,
            'registrado_por_id': int(id_user),
            'agora': agora_utc,
        })
        db.commit()

        ocorrencias_lista = []
        if ocorr_ausencia:
            ocorrencias_lista.append('Ausência')
        if ocorr_canc_emp:
            ocorrencias_lista.append('Cancelamento de empréstimo')

        resumo_texto = f"{conduta_label} ({conduta_detalhe})" if conduta_detalhe else conduta_label
        msg_sucesso = (
            f"Empréstimo cancelado ({qtd_remanejamentos_cancelados} colab. estornado(s)) e ocorrência registrada!"
            if eh_cancelamento_emp
            else "Ocorrência administrativa e conduta registradas com sucesso!"
        )

        return jsonify({
            'sucesso': True,
            'mensagem': msg_sucesso,
            'registro': {
                'categoria_ocorrencia': 'ADMINISTRATIVA',
                'ocorrencia_ausencia': ocorr_ausencia,
                'ocorrencia_cancelamento_emprestimo': ocorr_canc_emp,
                'ocorrencias_lista': ocorrencias_lista,
                'conduta_tipo': conduta_obj.codigo,
                'conduta_label': conduta_label,
                'conduta_detalhe': conduta_detalhe or '',
                'resumo_completo': resumo_texto,
                'registrado_por': autor_nome,
                'atualizado_em': dt_fmt,
            },
        }), 201
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao salvar ocorrência: {str(e)}'}), 500

    
@api_bp.route('/root/ccs-nao-mapeados', methods=['GET'])
@requer_permissao('ocorrencia_cc_externo')
def listar_ccs_nao_mapeados_root():
    """Retorna Centros de Custo ativos que NÃO pertencem a HCM ou HB (ex.: Copa, apoio, áreas externas)."""
    db = get_db()
    try:
        ccs_ativos = (
            db.query(CentroCusto.id, CentroCusto.codigo_cc, CentroCusto.nome)
            .filter(CentroCusto.ativo.is_(True))
            .order_by(CentroCusto.nome.asc())
            .all()
        )

        unidades_censo = (
            db.query(CensoInternacaoUnidade.nome_unidade)
            .order_by(CensoInternacaoUnidade.nome_unidade.asc())
            .all()
        )

        resultado = []
        vistos = set()

        def _eh_hcm_ou_hb(texto: str) -> bool:
            norm = _remover_acentos_upper(texto)
            if norm.startswith(('HB', 'HCM')):
                return True
            if re.search(r'\b(HB|HCM)\b', norm):
                return True
            if 'HOSPITAL DE BASE' in norm or 'HOSPITAL DA CRIANCA' in norm:
                return True
            return False

        for cc in ccs_ativos:
            nome_cc = str(cc.nome or '').strip()
            cod_cc = str(cc.codigo_cc or '').strip()
            if not nome_cc or _eh_hcm_ou_hb(nome_cc):
                continue
            label = f"{cod_cc} - {nome_cc}" if cod_cc else nome_cc
            chave = _normalizar_texto_setor(label)
            if chave not in vistos:
                vistos.add(chave)
                resultado.append({
                    'id': cc.id,
                    'codigo_cc': cod_cc,
                    'nome': nome_cc,
                    'label': label,
                })

        for (nome_un,) in unidades_censo:
            un_str = str(nome_un or '').strip()
            if not un_str or _eh_hcm_ou_hb(un_str):
                continue
            chave = _normalizar_texto_setor(un_str)
            if chave not in vistos:
                vistos.add(chave)
                resultado.append({
                    'id': None,
                    'codigo_cc': '',
                    'nome': un_str,
                    'label': un_str,
                })

        resultado.sort(key=lambda x: x['label'])
        hoje_br = (datetime.now(timezone.utc) - timedelta(hours=3)).date().isoformat()

        return jsonify({
            'sucesso': True,
            'data_padrao': hoje_br,
            'centros_custo': resultado,
        }), 200
    except Exception as e:
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao carregar Centros de Custo: {str(e)}'}), 500

@api_bp.route('/root/registro-ocorrencia-cc-externo', methods=['POST'])
@requer_permissao('ocorrencia_cc_externo')
def salvar_registro_ocorrencia_cc_externo_root():
    """Salva ocorrência registrada para Centros de Custo não mapeados em HCM ou HB."""
    id_user = session.get('usuario_id')
    data = request.json or {}
    cc_label = str(data.get('centro_custo_label') or '').strip()[:180]
    data_str = str(data.get('data_programacao') or '').strip()
    turno = str(data.get('turno') or 'DIURNO').strip().upper()
    relato = str(data.get('relato') or '').strip()

    if not cc_label or not data_str or turno not in ('DIURNO', 'NOTURNO'):
        return jsonify({'sucesso': False, 'mensagem': 'Centro de Custo, data e turno são obrigatórios.'}), 400

    if len(relato) < 5:
        return jsonify({'sucesso': False, 'mensagem': 'Descreva a ocorrência com pelo menos 5 caracteres.'}), 400

    try:
        data_prog = datetime.strptime(data_str, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'sucesso': False, 'mensagem': 'Data inválida.'}), 400

    db = get_db()
    try:
        _garantir_tabela_ocorrencia_conduta(db)
        db.execute(text("""
            ALTER TABLE ocorrencias_condutas_assistenciais
            DROP CONSTRAINT IF EXISTS uq_ocorr_conduta_unidade_data_turno
        """))
        db.execute(text("""
            ALTER TABLE ocorrencias_condutas_assistenciais
            ADD COLUMN IF NOT EXISTS categoria_ocorrencia VARCHAR(20) NOT NULL DEFAULT 'ADMINISTRATIVA'
        """))
        db.execute(text("""
            ALTER TABLE ocorrencias_condutas_assistenciais
            ADD COLUMN IF NOT EXISTS relato_assistencial TEXT NULL
        """))

        agora_utc = datetime.now(timezone.utc)
        db.execute(text("""
            INSERT INTO ocorrencias_condutas_assistenciais (
                nome_unidade, data_programacao, turno,
                categoria_ocorrencia, relato_assistencial,
                ocorrencia_ausencia, ocorrencia_cancelamento_emprestimo,
                conduta_tipo, conduta_label, conduta_detalhe,
                registrado_por_id, criado_em, atualizado_em
            ) VALUES (
                :nome_unidade, :data_programacao, :turno,
                'ASSISTENCIAL', :relato,
                FALSE, FALSE,
                'OCORRENCIA_CC_EXTERNO', 'Ocorrência • CC Não Mapeado (Fora HCM/HB)', :relato,
                :registrado_por_id, :agora, :agora
            )
        """), {
            'nome_unidade': cc_label,
            'data_programacao': data_prog,
            'turno': turno,
            'relato': relato,
            'registrado_por_id': int(id_user),
            'agora': agora_utc,
        })
        db.commit()

        return jsonify({
            'sucesso': True,
            'mensagem': 'Ocorrência registrada com sucesso e enviada ao Histórico de Ocorrência!',
        }), 201
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao registrar ocorrência: {str(e)}'}), 500




@api_bp.route('/root/historico-ocorrencias', methods=['GET'])
@requer_permissao('historico_ocorrencias')
def historico_ocorrencias_root():
    db = get_db()
    try:
        _garantir_tabela_ocorrencia_conduta(db)
        rows = db.execute(text("""
            SELECT
                oc.id,
                oc.nome_unidade,
                oc.data_programacao,
                oc.turno,
                COALESCE(oc.categoria_ocorrencia, 'ADMINISTRATIVA') AS categoria_ocorrencia,
                oc.relato_assistencial,
                oc.ocorrencia_ausencia,
                oc.ocorrencia_cancelamento_emprestimo,
                oc.conduta_tipo,
                oc.conduta_label,
                oc.conduta_detalhe,
                oc.atualizado_em,
                COALESCE(c.nome, 'Administrador') AS autor_nome
            FROM ocorrencias_condutas_assistenciais oc
            LEFT JOIN usuarios u ON u.id = oc.registrado_por_id
            LEFT JOIN colaboradores c ON c.id = u.colaborador_id
            ORDER BY oc.data_programacao DESC, oc.atualizado_em DESC, oc.id DESC
            LIMIT 300
        """)).fetchall()

        registros = []
        for row in rows:
            cat = (row.categoria_ocorrencia or 'ADMINISTRATIVA').upper()
            ocorr_lista = []
            if cat == 'ASSISTENCIAL':
                if row.conduta_tipo == 'OCORRENCIA_CC_EXTERNO':
                    ocorr_lista.append('CC Não Mapeado (Fora HCM/HB)')
                else:
                    ocorr_lista.append('Ocorrência Assistencial')
                resumo_txt = row.relato_assistencial or row.conduta_detalhe or row.conduta_label
            else:
                if row.ocorrencia_ausencia:
                    ocorr_lista.append('Ausência')
                if row.ocorrencia_cancelamento_emprestimo:
                    ocorr_lista.append('Cancelamento de empréstimo')
                resumo_txt = f"{row.conduta_label} ({row.conduta_detalhe})" if row.conduta_detalhe else row.conduta_label

            dt_fmt = (row.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if row.atualizado_em else '--'
            registros.append({
                'id': row.id,
                'nome_unidade': row.nome_unidade,
                'data_iso': row.data_programacao.strftime('%Y-%m-%d') if row.data_programacao else '',
                'data_br': row.data_programacao.strftime('%d/%m/%Y') if row.data_programacao else '--',
                'turno': row.turno,
                'categoria_ocorrencia': cat,
                'categoria_label': 'Ocorrência Assistencial' if cat == 'ASSISTENCIAL' else 'Ocorrência Administrativa',
                'ocorrencias_lista': ocorr_lista,
                'resumo_completo': resumo_txt,
                'conduta_label': row.conduta_label,
                'conduta_detalhe': row.conduta_detalhe or '',
                'registrado_por': row.autor_nome,
                'atualizado_em': dt_fmt,
            })

        return jsonify({'sucesso': True, 'ocorrencias': registros}), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao carregar histórico de ocorrências: {str(e)}'}), 500

    
@api_bp.route('/gestor/mapa-integrado/remanejamento', methods=['POST'])
@requer_permissao('mapa_integrada', 'mapa_executivo')
def registrar_remanejamento_mapa_integrado():
    """Registra empréstimo ou recebimento de colaborador diretamente pela tela Integrada com partida dobrada."""
    id_user = session.get('usuario_id')
    data = request.json or {}
    nome_unidade = str(data.get('nome_unidade') or '').strip()
    data_str = str(data.get('data_programacao') or '').strip()
    turno = str(data.get('turno') or '').strip().upper()
    tipo_mov = str(data.get('tipo') or '').strip().upper()
    unidade_contraparte = str(data.get('unidade_contraparte') or '').strip()
    justificativa = str(data.get('justificativa') or '').strip()

    try:
        quantidade = int(data.get('quantidade') or 0)
    except (TypeError, ValueError):
        quantidade = 0

    if not nome_unidade or not data_str or turno not in ('DIURNO', 'NOTURNO'):
        return jsonify({'sucesso': False, 'mensagem': 'Unidade, data e turno são obrigatórios.'}), 400

    if tipo_mov not in ('EMPRESTIMO', 'RECEBIMENTO'):
        return jsonify({'sucesso': False, 'mensagem': 'Selecione Emprestar ou Receber.'}), 400

    if quantidade < 1 or quantidade > 15:
        return jsonify({'sucesso': False, 'mensagem': 'Informe uma quantidade válida (entre 1 e 15 colaboradores).'}), 400

    if not unidade_contraparte or unidade_contraparte == nome_unidade:
        return jsonify({'sucesso': False, 'mensagem': 'Selecione uma unidade contraparte válida e diferente da atual.'}), 400

    if not justificativa:
        return jsonify({'sucesso': False, 'mensagem': 'Informe a justificativa da movimentação.'}), 400

    try:
        data_prog = datetime.strptime(data_str, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'sucesso': False, 'mensagem': 'Data inválida.'}), 400

    db = get_db()
    try:
        agora_utc = datetime.now(timezone.utc)
        uid_int = int(id_user)

        prog_atual = _obter_ou_criar_rascunho_contraparte(
            db=db,
            nome_unidade_contra=nome_unidade,
            data_prog=data_prog,
            turno=turno,
            usuario_id=uid_int,
            agora_utc=agora_utc,
        )

        if tipo_mov == 'EMPRESTIMO' and prog_atual.qtd_colaboradores_programados > 0:
            if (prog_atual.qtd_colaboradores_efetivos - quantidade) < 1:
                db.rollback()
                return jsonify({
                    'sucesso': False,
                    'mensagem': f'Não é possível emprestar {quantidade} colaborador(es): a unidade ficaria com menos de 1 colaborador efetivo.'
                }), 400

        just_formatada = f"[Integrada] {justificativa}"

        db.add(RemanejamentoAssistencial(
            programacao_id=prog_atual.id,
            origem_programacao_id=None,
            tipo=tipo_mov,
            quantidade=quantidade,
            unidade_contraparte=unidade_contraparte,
            justificativa=just_formatada,
        ))
        db.flush()

        prog_contra = _obter_ou_criar_rascunho_contraparte(
            db=db,
            nome_unidade_contra=unidade_contraparte,
            data_prog=data_prog,
            turno=turno,
            usuario_id=uid_int,
            agora_utc=agora_utc,
        )

        tipo_inverso = 'RECEBIMENTO' if tipo_mov == 'EMPRESTIMO' else 'EMPRESTIMO'
        db.add(RemanejamentoAssistencial(
            programacao_id=prog_contra.id,
            origem_programacao_id=prog_atual.id,
            tipo=tipo_inverso,
            quantidade=quantidade,
            unidade_contraparte=nome_unidade,
            justificativa=just_formatada,
        ))
        db.flush()

        _recalcular_saldos_programacao(db, prog_atual)
        _recalcular_saldos_programacao(db, prog_contra)

        db.commit()

        acao_lbl = (
            f"Empréstimo de -{quantidade} colab. para {unidade_contraparte}"
            if tipo_mov == 'EMPRESTIMO'
            else f"Recebimento de +{quantidade} colab. de {unidade_contraparte}"
        )
        return jsonify({
            'sucesso': True,
            'mensagem': f'{acao_lbl} registrado com sucesso e sincronizado nos relatórios!'
        }), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao registrar movimentação: {str(e)}'}), 500
```

### Arquivo: `app/models/__init__.py`
```python
# (Arquivo vazio)
```

### Arquivo: `app/models/models.py`
```python
from datetime import datetime, timezone
from sqlalchemy import (
    Column, Integer, String, Boolean, Date, DateTime, Text,
    ForeignKey, CheckConstraint, UniqueConstraint, Index, Numeric, func, text
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Unidade(Base):
    __tablename__ = "unidades"
    id = Column(Integer, primary_key=True)
    codigo_unidade = Column(String(20), unique=True, nullable=False)
    nome = Column(String(120), nullable=False)
    ativo = Column(Boolean, default=True, nullable=False)


class CentroCusto(Base):
    __tablename__ = "centros_custo"
    __table_args__ = (
        Index("ix_centros_custo_unidade_id", "unidade_id"),
        Index("ix_centros_custo_ativo_nome", "ativo", "nome"),
    )

    id = Column(Integer, primary_key=True)
    codigo_cc = Column(String(30), unique=True, nullable=False, index=True)
    nome = Column(String(150), nullable=False)
    unidade_id = Column(Integer, ForeignKey("unidades.id", ondelete="RESTRICT"), nullable=False)
    ativo = Column(Boolean, default=True, nullable=False)

    unidade = relationship("Unidade")


class Cargo(Base):
    __tablename__ = "cargos"
    id = Column(Integer, primary_key=True)
    codigo_cargo = Column(String(30), unique=True, nullable=False)
    titulo = Column(String(120), nullable=False)


class Colaborador(Base):
    __tablename__ = "colaboradores"
    __table_args__ = (
        Index("ix_colaboradores_cc_ativo", "centro_custo_id", "ativo"),
        Index("ix_colaboradores_cargo_id", "cargo_id"),
        Index("ix_colaboradores_nome", "nome"),
        Index(
            "ix_colaboradores_nome_trgm",
            "nome",
            postgresql_using="gin",
            postgresql_ops={"nome": "gin_trgm_ops"},
        ),
        Index(
            "ix_colaboradores_cracha_trgm",
            "cracha",
            postgresql_using="gin",
            postgresql_ops={"cracha": "gin_trgm_ops"},
        ),
        Index(
            "ix_colaboradores_cracha_ativo_partial",
            "cracha",
            postgresql_where=text("ativo IS TRUE"),
        ),
    )

    id = Column(Integer, primary_key=True)
    cracha = Column(String(20), unique=True, nullable=False, index=True)
    nome = Column(String(150), nullable=False)
    sexo = Column(String(10), nullable=True)
    cpf = Column(String(11), unique=True, nullable=False, index=True)
    data_nascimento = Column(Date, nullable=False)
    email = Column(String(150), nullable=True)
    cargo_id = Column(Integer, ForeignKey("cargos.id", ondelete="RESTRICT"), nullable=False)
    centro_custo_id = Column(Integer, ForeignKey("centros_custo.id", ondelete="RESTRICT"), nullable=False)
    ativo = Column(Boolean, default=True, nullable=False)

    cargo = relationship("Cargo")
    centro_custo = relationship("CentroCusto")


class Usuario(Base):
    __tablename__ = "usuarios"
    __table_args__ = (
        CheckConstraint("role IN ('ROOT', 'GESTOR')", name="ck_role_usuario"),
        Index("ix_usuarios_role_ativo", "role", "ativo"),
    )

    id = Column(Integer, primary_key=True)
    colaborador_id = Column(Integer, ForeignKey("colaboradores.id", ondelete="RESTRICT"), unique=True, nullable=False)
    senha_hash = Column(String(255), nullable=True)
    role = Column(String(20), default="GESTOR", nullable=False)
    ativo = Column(Boolean, default=True, nullable=False)
    session_token = Column(String(64), nullable=True, index=True)
    ultimo_acesso_em = Column(DateTime(timezone=True), nullable=True)
    criado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    perfil_id = Column(Integer, ForeignKey("perfis_acesso.id", ondelete="SET NULL"), nullable=True, index=True)
    perfil_acesso = relationship("PerfilAcesso", back_populates="usuarios")

    colaborador = relationship("Colaborador")
    centros_custo = relationship("UsuarioCentroCusto", back_populates="usuario", cascade="all, delete-orphan")


class UsuarioCentroCusto(Base):
    __tablename__ = "usuario_centros_custo"
    __table_args__ = (
        Index("ix_usuario_cc_centro_custo_id", "centro_custo_id"),
    )

    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"), primary_key=True)
    centro_custo_id = Column(Integer, ForeignKey("centros_custo.id", ondelete="CASCADE"), primary_key=True)
    usuario = relationship("Usuario", back_populates="centros_custo")
    centro_custo = relationship("CentroCusto")


class ConviteAcesso(Base):
    __tablename__ = "convites_acesso"
    __table_args__ = (
        CheckConstraint("status IN ('DISPONIVEL', 'UTILIZADO', 'EXPIRADO', 'CANCELADO')", name="ck_status_convite"),
        Index("ix_convites_status_criado", "status", "criado_em"),
        Index("ix_convites_colaborador_status", "colaborador_id", "status"),
        Index(
            "ix_convites_disponivel_expira",
            "colaborador_id",
            "expira_em",
            postgresql_where=text("status = 'DISPONIVEL'"),
        ),
    )

    id = Column(Integer, primary_key=True)
    codigo_hash = Column(String(64), unique=True, nullable=False, index=True)
    colaborador_id = Column(Integer, ForeignKey("colaboradores.id", ondelete="RESTRICT"), nullable=False)
    email_destino = Column(String(150), nullable=False)
    perfil_id = Column(Integer, ForeignKey("perfis_acesso.id", ondelete="SET NULL"), nullable=True)
    status = Column(String(20), default="DISPONIVEL", nullable=False)
    expira_em = Column(DateTime(timezone=True), nullable=False)
    criado_por_id = Column(Integer, ForeignKey("usuarios.id", ondelete="RESTRICT"), nullable=False)
    criado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    utilizado_em = Column(DateTime(timezone=True), nullable=True)

    colaborador = relationship("Colaborador")
    perfil_acesso = relationship("PerfilAcesso")
    centros_custo = relationship("ConviteCentroCusto", back_populates="convite", cascade="all, delete-orphan")


class ConviteCentroCusto(Base):
    __tablename__ = "convite_centros_custo"
    __table_args__ = (
        Index("ix_convite_cc_centro_custo_id", "centro_custo_id"),
    )

    convite_id = Column(Integer, ForeignKey("convites_acesso.id", ondelete="CASCADE"), primary_key=True)
    centro_custo_id = Column(Integer, ForeignKey("centros_custo.id", ondelete="CASCADE"), primary_key=True)

    convite = relationship("ConviteAcesso", back_populates="centros_custo")
    centro_custo = relationship("CentroCusto")


class OcorrenciaFalta(Base):
    __tablename__ = "ocorrencias_faltas"
    __table_args__ = (
        UniqueConstraint("colaborador_id", "data_ocorrencia", name="uq_colaborador_data_falta"),
        CheckConstraint("status IN ('PENDENTE', 'ANALISADA')", name="ck_status_ocorrencia"),
        Index("ix_ocorrencias_status_data", "status", "data_ocorrencia"),
        Index("ix_ocorrencias_cc_status_data", "centro_custo_id", "status", "data_ocorrencia"),
        Index("ix_ocorrencias_cc_data", "centro_custo_id", "data_ocorrencia"),
    )

    id = Column(Integer, primary_key=True)
    colaborador_id = Column(Integer, ForeignKey("colaboradores.id", ondelete="RESTRICT"), nullable=False)
    centro_custo_id = Column(Integer, ForeignKey("centros_custo.id", ondelete="RESTRICT"), nullable=False)
    data_ocorrencia = Column(Date, nullable=False, index=True)
    status = Column(String(20), default="PENDENTE", nullable=False)
    importado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    colaborador = relationship("Colaborador")
    centro_custo = relationship("CentroCusto")
    analise = relationship("AnaliseFalta", back_populates="ocorrencia", uselist=False, cascade="all, delete-orphan")


class AnaliseFalta(Base):
    __tablename__ = "analises_faltas"
    __table_args__ = (
        CheckConstraint(
            "NOT (autorizado_hora_extra = FALSE AND conseguiu_he_cobertura = TRUE)",
            name="ck_consistencia_hora_extra_cobertura",
        ),
        Index("ix_analises_avaliador_respondido", "avaliador_id", "respondido_em"),
        Index("ix_analises_respondido_em", "respondido_em"),
        Index(
            "ix_analises_cobridor_ocorrencia",
            "cobridor_colaborador_id",
            "ocorrencia_id",
            postgresql_where=text("cobridor_colaborador_id IS NOT NULL"),
        ),
    )

    id = Column(Integer, primary_key=True)
    ocorrencia_id = Column(Integer, ForeignKey("ocorrencias_faltas.id", ondelete="CASCADE"), unique=True, nullable=False)
    avaliador_id = Column(Integer, ForeignKey("usuarios.id", ondelete="RESTRICT"), nullable=False)
    ausencia_programada = Column(Boolean, default=False, nullable=False)
    comunicada_2h_antecedencia = Column(Boolean, nullable=True)
    foi_troca_folga = Column(Boolean, default=False, nullable=True)
    autorizado_hora_extra = Column(Boolean, nullable=True)
    autorizador_he_nome = Column(String(150), nullable=True)
    conseguiu_he_cobertura = Column(Boolean, nullable=True)
    cobridor_colaborador_id = Column(Integer, ForeignKey("colaboradores.id", ondelete="RESTRICT"), nullable=True)
    cobridor_centro_custo_id = Column(Integer, ForeignKey("centros_custo.id", ondelete="RESTRICT"), nullable=True)
    redividiu_equipe = Column(Boolean, nullable=True)
    qtd_pacientes = Column(Integer, nullable=True)
    qtd_colaboradores = Column(Integer, nullable=True)
    justificativa_nao_redimensionada = Column(Text, nullable=True)
    respondido_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    ocorrencia = relationship("OcorrenciaFalta", back_populates="analise")
    avaliador = relationship("Usuario")
    cobridor = relationship("Colaborador", foreign_keys=[cobridor_colaborador_id])
    cobridor_centro_custo = relationship("CentroCusto", foreign_keys=[cobridor_centro_custo_id])


class LogEnvioEmail(Base):
    __tablename__ = "logs_envio_email"
    __table_args__ = (
        CheckConstraint("status_envio IN ('ENVIADO', 'ERRO')", name="ck_status_log_email"),
        Index("ix_logs_email_convite_id", "convite_id"),
    )

    id = Column(Integer, primary_key=True)
    convite_id = Column(Integer, ForeignKey("convites_acesso.id", ondelete="CASCADE"), nullable=False)
    destinatario = Column(String(150), nullable=False)
    status_envio = Column(String(20), nullable=False)
    detalhe_erro = Column(Text, nullable=True)
    tentativa_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)


class HistoricoAnaliseDesfeita(Base):
    __tablename__ = "historico_analises_desfeitas"
    __table_args__ = (
        Index("ix_hist_desfeitas_ocorrencia_id", "ocorrencia_id"),
        Index("ix_hist_desfeitas_usuario_desfeito", "desfeito_por_id", "desfeito_em"),
        Index("ix_hist_desfeitas_cc_desfeito", "centro_custo_id", "desfeito_em"),
        Index(
            "ix_hist_desfeitas_transf_colab",
            "colaborador_id",
            "desfeito_em",
            postgresql_where=text("motivo LIKE 'Transferência de Centro de Custo%'"),
        ),
    )

    id = Column(Integer, primary_key=True)
    ocorrencia_id = Column(Integer, ForeignKey("ocorrencias_faltas.id", ondelete="CASCADE"), nullable=False)
    colaborador_id = Column(Integer, ForeignKey("colaboradores.id", ondelete="CASCADE"), nullable=False)
    centro_custo_id = Column(Integer, ForeignKey("centros_custo.id", ondelete="CASCADE"), nullable=False)
    data_ocorrencia = Column(Date, nullable=False)
    desfeito_por_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)
    motivo = Column(Text, nullable=False)
    dados_analise_anterior = Column(Text, nullable=True)
    desfeito_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)


class CensoInternacaoUnidade(Base):
    __tablename__ = "censo_internacao_unidades"
    __table_args__ = (
        Index("ix_censo_internacao_atualizado_em", "atualizado_em"),
    )

    id = Column(Integer, primary_key=True)
    nome_unidade = Column(String(180), unique=True, nullable=False, index=True)
    qtd_internacao = Column(Integer, default=0, nullable=False)
    qtd_altas = Column(Integer, default=0, nullable=False)
    qtd_leitos_cedidos = Column(Integer, default=0, nullable=False)
    qtd_leitos_regulados = Column(Integer, default=0, nullable=False)
    atualizado_em = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )


class ProgramacaoAssistencial(Base):
    __tablename__ = "programacoes_assistenciais"
    __table_args__ = (
        UniqueConstraint(
            "nome_unidade", "data_programacao", "turno",
            name="uq_prog_assistencial_unidade_data_turno",
        ),
        CheckConstraint("turno IN ('DIURNO', 'NOTURNO')", name="ck_prog_turno"),
        CheckConstraint("qtd_colaboradores_programados >= 0", name="ck_prog_colab_prog"),
        CheckConstraint("leitos_fisicos >= 0", name="ck_prog_leitos_fisicos"),
        CheckConstraint("leitos_bloqueados >= 0", name="ck_prog_leitos_bloq"),
        Index("ix_prog_assistencial_data_turno", "data_programacao", "turno"),
        Index("ix_prog_assistencial_gestor_atualizado", "gestor_id", "atualizado_em"),
        Index("ix_prog_assistencial_atualizado_em", "atualizado_em"),
    )

    id = Column(Integer, primary_key=True)
    nome_unidade = Column(String(180), nullable=False, index=True)
    gestor_id = Column(Integer, ForeignKey("usuarios.id", ondelete="RESTRICT"), nullable=False)
    data_programacao = Column(Date, nullable=False, index=True)
    turno = Column(String(15), nullable=False)
    qtd_colaboradores_programados = Column(Integer, nullable=False)
    leitos_fisicos = Column(Integer, nullable=False)
    leitos_bloqueados = Column(Integer, default=0, nullable=False)
    qtd_emprestados = Column(Integer, default=0, nullable=False)
    qtd_recebidos = Column(Integer, default=0, nullable=False)
    qtd_colaboradores_efetivos = Column(Integer, nullable=False)
    qtd_aux_12h = Column(Integer, default=0, nullable=False)
    qtd_aux_6h_manha = Column(Integer, default=0, nullable=False)
    qtd_aux_6h_tarde = Column(Integer, default=0, nullable=False)
    tem_colaboradores_novos = Column(Boolean, default=False, nullable=False)
    qtd_colaboradores_novos = Column(Integer, default=0, nullable=False)
    pacientes_colaboradores_novos = Column(Integer, default=0, nullable=False)
    detalhe_colaboradores_novos = Column(Text, nullable=True)

    pacientes_internados = Column(Integer, default=0, nullable=False)
    leitos_operacionais = Column(Integer, default=0, nullable=False)
    leitos_vagos = Column(Integer, default=0, nullable=False)
    taxa_ocupacao = Column(Numeric(6, 2), default=0, nullable=False)
    pacientes_por_colaborador = Column(Numeric(6, 2), default=0, nullable=False)
    leitos_por_colaborador = Column(Numeric(6, 2), default=0, nullable=False)
    observacao = Column(Text, nullable=True)
    criado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    atualizado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    gestor = relationship("Usuario")
    remanejamentos = relationship(
        "RemanejamentoAssistencial",
        back_populates="programacao",
        foreign_keys="RemanejamentoAssistencial.programacao_id",
        cascade="all, delete-orphan",
    )


class RemanejamentoAssistencial(Base):
    __tablename__ = "remanejamentos_assistenciais"
    __table_args__ = (
        CheckConstraint("tipo IN ('EMPRESTIMO', 'RECEBIMENTO')", name="ck_remanejamento_tipo"),
        CheckConstraint("quantidade > 0", name="ck_remanejamento_qtd"),
        Index("ix_remanejamento_prog_id", "programacao_id"),
        Index("ix_remanejamento_origem_prog_id", "origem_programacao_id"),
    )

    id = Column(Integer, primary_key=True)
    programacao_id = Column(
        Integer,
        ForeignKey("programacoes_assistenciais.id", ondelete="CASCADE"),
        nullable=False,
    )
    origem_programacao_id = Column(
        Integer,
        ForeignKey("programacoes_assistenciais.id", ondelete="CASCADE"),
        nullable=True,
    )
    tipo = Column(String(20), nullable=False)
    quantidade = Column(Integer, nullable=False)
    unidade_contraparte = Column(String(180), nullable=False)
    justificativa = Column(Text, nullable=True)

    programacao = relationship(
        "ProgramacaoAssistencial",
        back_populates="remanejamentos",
        foreign_keys=[programacao_id],
    )


class CoordenadorSupervisor(Base):
    __tablename__ = "coordenadores_supervisores"
    __table_args__ = (
        Index("ix_coord_sup_ativo_nome", "ativo", "nome"),
        Index("ix_coord_sup_nome_lower", func.lower("nome")),
        Index("ix_coord_sup_usuario_id", "usuario_id"),
    )

    id = Column(Integer, primary_key=True)
    nome = Column(String(150), unique=True, nullable=False)
    cargo_funcao = Column(String(80), default="GER/COORD/SUP", nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="SET NULL"), nullable=True)
    ativo = Column(Boolean, default=True, nullable=False)
    criado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    atualizado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    usuario = relationship("Usuario")


class SolicitacaoHoraExtra(Base):
    """
    Solicitações de Hora Extra enviadas pelo GESTOR na Programação Assistencial
    para aprovação do perfil ROOT / Coordenação / Plantão Administrativo.
    """
    __tablename__ = "solicitacoes_hora_extra"
    __table_args__ = (
        CheckConstraint("turno IN ('DIURNO', 'NOTURNO')", name="ck_sol_he_turno"),
        CheckConstraint("status IN ('PENDENTE', 'APROVADA', 'RECUSADA')", name="ck_sol_he_status"),
        CheckConstraint("qtd_horas_extras > 0", name="ck_sol_he_qtd"),
        Index("ix_sol_he_status_data", "status", "data_programacao"),
        Index("ix_sol_he_aprovador_status", "aprovador_usuario_id", "status"),
    )

    id = Column(Integer, primary_key=True)
    programacao_id = Column(
        Integer,
        ForeignKey("programacoes_assistenciais.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    nome_unidade = Column(String(180), nullable=False, index=True)
    data_programacao = Column(Date, nullable=False, index=True)
    turno = Column(String(15), nullable=False)

    solicitante_usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="RESTRICT"), nullable=False)
    grupo_aprovador = Column(String(30), nullable=False)  # PLANTAO_ADM | COORDENACAO
    aprovador_nome = Column(String(150), nullable=False)
    aprovador_coordenador_id = Column(
        Integer,
        ForeignKey("coordenadores_supervisores.id", ondelete="SET NULL"),
        nullable=True,
    )
    aprovador_usuario_id = Column(
        Integer,
        ForeignKey("usuarios.id", ondelete="SET NULL"),
        nullable=True,
    )

    qtd_horas_extras = Column(Integer, default=1, nullable=False)
    justificativas_json = Column(Text, nullable=True)

    status = Column(String(20), default="PENDENTE", nullable=False)
    motivo_resposta = Column(Text, nullable=True)
    respondido_por_id = Column(Integer, ForeignKey("usuarios.id", ondelete="SET NULL"), nullable=True)
    respondido_em = Column(DateTime(timezone=True), nullable=True)

    criado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    atualizado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    programacao = relationship("ProgramacaoAssistencial")
    solicitante = relationship("Usuario", foreign_keys=[solicitante_usuario_id])
    aprovador_usuario = relationship("Usuario", foreign_keys=[aprovador_usuario_id])
    respondido_por = relationship("Usuario", foreign_keys=[respondido_por_id])


class LeitoFisicoUnidade(Base):
    __tablename__ = "leitos_fisicos_unidades"
    __table_args__ = (
        Index("ix_leitos_fisicos_codigo_cc", "codigo_cc"),
        Index("ix_leitos_fisicos_setor_norm", "setor_normalizado"),
        Index("ix_leitos_fisicos_nome_lower", func.lower("nome_setor")),
    )

    id = Column(Integer, primary_key=True)
    codigo_cc = Column(String(30), nullable=True)
    nome_setor = Column(String(180), unique=True, nullable=False)
    setor_normalizado = Column(String(180), nullable=False)
    qtd_leitos = Column(Integer, default=0, nullable=False)
    qtd_leitos_pcp = Column(Integer, default=0, nullable=False)
    total_leitos = Column(Integer, default=0, nullable=False)
    atualizado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)


class MapaAssistencialUnidadeConfig(Base):
    __tablename__ = "mapa_assistencial_unidades_config"
    __table_args__ = (
        Index("ix_mapa_un_cfg_ativo", "ativo_mapa"),
    )

    id = Column(Integer, primary_key=True)
    nome_unidade = Column(String(180), unique=True, nullable=False, index=True)
    ativo_mapa = Column(Boolean, default=True, nullable=False)
    atualizado_em = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )


class OcorrenciaCondutaAssistencial(Base):
    __tablename__ = "ocorrencias_condutas_assistenciais"
    __table_args__ = (
        CheckConstraint("turno IN ('DIURNO', 'NOTURNO')", name="ck_ocorr_conduta_turno"),
        CheckConstraint(
            "categoria_ocorrencia IN ('ASSISTENCIAL', 'ADMINISTRATIVA')",
            name="ck_ocorr_conduta_categoria",
        ),
        Index("ix_ocorr_conduta_data_turno", "data_programacao", "turno"),
        Index("ix_ocorr_conduta_categoria", "categoria_ocorrencia"),
    )

    id = Column(Integer, primary_key=True)
    nome_unidade = Column(String(180), nullable=False, index=True)
    data_programacao = Column(Date, nullable=False, index=True)
    turno = Column(String(15), nullable=False)

    categoria_ocorrencia = Column(String(20), default="ADMINISTRATIVA", server_default="ADMINISTRATIVA", nullable=False)
    relato_assistencial = Column(Text, nullable=True)

    ocorrencia_ausencia = Column(Boolean, default=False, nullable=False)
    ocorrencia_cancelamento_emprestimo = Column(Boolean, default=False, nullable=False)

    conduta_tipo = Column(String(60), nullable=False)
    conduta_label = Column(String(120), nullable=False)
    conduta_detalhe = Column(Text, nullable=True)

    registrado_por_id = Column(Integer, ForeignKey("usuarios.id", ondelete="RESTRICT"), nullable=False)
    criado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    atualizado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    registrado_por = relationship("Usuario")


class CondutaAssistencialCatalogo(Base):
    __tablename__ = "condutas_assistenciais_catalogo"
    __table_args__ = (
        CheckConstraint(
            "tipo_complemento IN ('NENHUM', 'SETORES_ORIGEM', 'TEXTO_LIVRE')",
            name="ck_conduta_cat_complemento",
        ),
        Index("ix_conduta_cat_ativo_ordem", "ativo", "ordem"),
        Index("ix_conduta_cat_nome_lower", func.lower("nome")),
    )

    id = Column(Integer, primary_key=True)
    codigo = Column(String(60), unique=True, nullable=False)
    nome = Column(String(120), unique=True, nullable=False)
    tipo_complemento = Column(String(25), default="NENHUM", nullable=False)
    ordem = Column(Integer, default=10, nullable=False)
    ativo = Column(Boolean, default=True, nullable=False)
    criado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    atualizado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)


class AgrupamentoAssistencialUnidade(Base):
    __tablename__ = "agrupamentos_assistenciais_unidades"
    __table_args__ = (
        Index("ix_agrup_assist_grupo", "grupo_codigo"),
    )

    id = Column(Integer, primary_key=True)
    nome_unidade = Column(String(180), unique=True, nullable=False, index=True)
    grupo_codigo = Column(String(50), nullable=False)
    grupo_label = Column(String(80), nullable=False)
    ordem = Column(Integer, default=10, nullable=False)
    atualizado_em = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )


class PerfilAcesso(Base):
    __tablename__ = "perfis_acesso"
    __table_args__ = (
        Index("ix_perfis_acesso_ativo_nome", "ativo", "nome"),
    )

    id = Column(Integer, primary_key=True)
    codigo = Column(String(60), unique=True, nullable=False, index=True)
    nome = Column(String(100), unique=True, nullable=False)
    descricao = Column(String(255), nullable=True)
    escopo_global = Column(Boolean, default=False, nullable=False)
    is_superadmin = Column(Boolean, default=False, nullable=False)
    is_sistema = Column(Boolean, default=False, nullable=False)
    ativo = Column(Boolean, default=True, nullable=False)
    criado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    atualizado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    permissoes = relationship(
        "PerfilPermissao",
        back_populates="perfil",
        cascade="all, delete-orphan",
    )
    usuarios = relationship("Usuario", back_populates="perfil_acesso")


class PerfilPermissao(Base):
    __tablename__ = "perfil_permissoes"

    perfil_id = Column(
        Integer,
        ForeignKey("perfis_acesso.id", ondelete="CASCADE"),
        primary_key=True,
    )
    permissao_codigo = Column(String(60), primary_key=True)

    perfil = relationship("PerfilAcesso", back_populates="permissoes")
```

### Arquivo: `app/services/__init__.py`
```python
# (Arquivo vazio)
```

### Arquivo: `app/services/conector_oracle.py`
```python
# conector_oracle.py
import os
from typing import Optional
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# Localiza a raiz do projeto (Analise_Hr) e carrega o .env de lá
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
load_dotenv(os.path.join(ROOT_DIR, ".env"))


class OracleConnector:
    def __init__(self):
        self.user = os.getenv("ORACLE_USER")
        self.password = os.getenv("ORACLE_PASSWORD")
        self.host = os.getenv("ORACLE_HOST")
        port_env = os.getenv("ORACLE_PORT")
        self.port = int(port_env) if port_env else 1521
        self.service_name = os.getenv("ORACLE_SERVICE_NAME")
        self.schema = os.getenv("ORACLE_SCHEMA")
        self.engine = None

    def conectar(self):
        try:
            connection_url = URL.create(
                "oracle+oracledb",
                username=self.user,
                password=self.password,
                host=self.host,
                port=self.port,
                query={"service_name": self.service_name},
            )
            self.engine = create_engine(connection_url)

            with self.engine.connect():
                pass

            print("✅ Conexão com Oracle realizada com sucesso!")
            return True

        except Exception as e:
            print(f"❌ Erro ao conectar no Oracle: {e}")
            return False

    def executar_query(self, query: str, chunksize: Optional[int] = None) -> pd.DataFrame:
        if not self.engine:
            print("⚠️ Você precisa chamar .conectar() primeiro!")
            return pd.DataFrame()

        try:
            print("🔄 Executando query...")
            df = pd.read_sql(query, self.engine, chunksize=chunksize)

            if isinstance(df, pd.DataFrame):
                df_final = df
            else:
                df_final = pd.concat(list(df), ignore_index=True)

            print(f"✅ Query executada com sucesso! Total de linhas: {len(df_final)}")
            return df_final

        except Exception as e:
            print(f"❌ Erro ao executar query: {e}")
            return pd.DataFrame()

    def fechar_conexao(self):
        if self.engine:
            self.engine.dispose()
            print("🔌 Conexão encerrada.")
```

### Arquivo: `app/services/cookie_service.py`
```python
import os
import secrets
from datetime import datetime, timedelta, timezone
from flask import session

INATIVIDADE_MAXIMA_MINUTOS = 30


class CookieService:
    @staticmethod
    def configurar_seguranca_sessao(app):
        """Configura cookies de sessão seguros (HTTPS automático no Render)."""
        app.secret_key = os.getenv('SECRET_KEY', 'chave_secreta_analise_hr_2026')
        eh_producao = os.getenv('FLASK_ENV') == 'production' or os.getenv('RENDER') is not None

        app.config['SESSION_COOKIE_HTTPONLY'] = True
        app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
        app.config['SESSION_COOKIE_SECURE'] = eh_producao
        app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=8)

    @staticmethod
    def iniciar_sessao_usuario(db, usuario_row) -> str:
        """
        Gera um novo session_token exclusivo no banco (derrubando sessões de outras máquinas)
        e inicializa a sessão do Flask.
        """
        from app.models.models import Usuario

        novo_token = secrets.token_hex(32)
        agora = datetime.now(timezone.utc)

        db.query(Usuario).filter(Usuario.id == usuario_row.id).update(
            {
                'session_token': novo_token,
                'ultimo_acesso_em': agora,
            },
            synchronize_session=False,
        )
        db.commit()

        session.clear()
        session.permanent = True
        session['usuario_id'] = usuario_row.id
        session['usuario_nome'] = usuario_row.nome
        session['cracha'] = usuario_row.cracha
        session['usuario_perfil'] = (usuario_row.role or 'GESTOR').strip().upper()
        session['session_token'] = novo_token

        return novo_token

    @staticmethod
    def validar_sessao_unica_e_atividade(db) -> tuple[bool, str | None, str | None]:
        """
        Valida se o usuário logado continua ativo, se não logou em outro dispositivo
        e se não ultrapassou 30 minutos de inatividade.
        Retorna: (valida, codigo_motivo, mensagem_amigavel)
        """
        from app.models.models import Usuario

        usuario_id = session.get('usuario_id')
        token_sessao = session.get('session_token')

        if not usuario_id or not token_sessao:
            session.clear()
            return False, 'nao_autenticado', 'Sessão inválida. Faça login novamente.'

        row = (
            db.query(
                Usuario.ativo,
                Usuario.role,
                Usuario.session_token,
                Usuario.ultimo_acesso_em,
            )
            .filter(Usuario.id == usuario_id)
            .first()
        )

        if not row or not row.ativo:
            session.clear()
            return False, 'bloqueado', 'Seu acesso foi desativado. Contate o RH.'

        # 1. Verifica login simultâneo em outro dispositivo
        if not row.session_token or row.session_token != token_sessao:
            session.clear()
            return (
                False,
                'outro_dispositivo',
                'Sua conta foi acessada em outro dispositivo. Esta sessão foi desconectada.',
            )

        # 2. Verifica inatividade > 30 minutos
        agora = datetime.now(timezone.utc)
        if row.ultimo_acesso_em:
            ultimo = (
                row.ultimo_acesso_em.replace(tzinfo=timezone.utc)
                if row.ultimo_acesso_em.tzinfo is None
                else row.ultimo_acesso_em
            )
            if agora - ultimo > timedelta(minutes=INATIVIDADE_MAXIMA_MINUTOS):
                db.query(Usuario).filter(Usuario.id == usuario_id).update(
                    {'session_token': None}, synchronize_session=False
                )
                db.commit()
                session.clear()
                return (
                    False,
                    'inatividade',
                    'Sua sessão expirou após 30 minutos de inatividade. Faça login novamente.',
                )

        # Atualiza timestamp de atividade e sincroniza perfil caso tenha sido alterado pelo ROOT
        session['usuario_perfil'] = (row.role or 'GESTOR').strip().upper()
        db.query(Usuario).filter(Usuario.id == usuario_id).update(
            {'ultimo_acesso_em': agora}, synchronize_session=False
        )
        db.commit()

        return True, None, None

    @staticmethod
    def encerrar_sessao(db=None, response=None):
        """Invalida o token no banco e limpa os cookies do navegador."""
        from app.models.models import Usuario

        usuario_id = session.get('usuario_id')
        if db is not None and usuario_id:
            db.query(Usuario).filter(Usuario.id == usuario_id).update(
                {'session_token': None}, synchronize_session=False
            )
            db.commit()

        session.clear()
        session.modified = True
        if response:
            response.delete_cookie('session', path='/')
        return response
    @staticmethod
    def verificar_apenas_status(db) -> tuple[bool, str | None, str | None]:
        """
        Checa se a sessão continua válida (usado pelo heartbeat de 7s)
        SEM renovar o timestamp de atividade do usuário.
        """
        from app.models.models import Usuario

        usuario_id = session.get('usuario_id')
        token_sessao = session.get('session_token')

        if not usuario_id or not token_sessao:
            session.clear()
            return False, 'nao_autenticado', 'Sessão encerrada.'

        row = (
            db.query(Usuario.ativo, Usuario.session_token, Usuario.ultimo_acesso_em)
            .filter(Usuario.id == usuario_id)
            .first()
        )

        if not row or not row.ativo:
            session.clear()
            return False, 'bloqueado', 'Seu acesso foi desativado. Contate o RH.'

        if not row.session_token or row.session_token != token_sessao:
            session.clear()
            return (
                False,
                'outro_dispositivo',
                'Detectamos um novo login com o seu usuário em outro dispositivo. Por segurança, esta sessão será desconectada.',
            )

        agora = datetime.now(timezone.utc)
        if row.ultimo_acesso_em:
            ultimo = (
                row.ultimo_acesso_em.replace(tzinfo=timezone.utc)
                if row.ultimo_acesso_em.tzinfo is None
                else row.ultimo_acesso_em
            )
            if agora - ultimo > timedelta(minutes=INATIVIDADE_MAXIMA_MINUTOS):
                db.query(Usuario).filter(Usuario.id == usuario_id).update(
                    {'session_token': None}, synchronize_session=False
                )
                db.commit()
                session.clear()
                return (
                    False,
                    'inatividade',
                    'Sua sessão ficou inativa por 30 minutos sem atividade no sistema. Por medida de segurança, você será desconectado.',
                )

        return True, None, None
```

### Arquivo: `app/services/etl_censo_local.py`
```python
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
```

### Arquivo: `app/services/etl_estrutura.py`
```python
import os
import sys
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.dialects.postgresql import insert as pg_insert
from werkzeug.security import check_password_hash, generate_password_hash




ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

load_dotenv(os.path.join(ROOT_DIR, ".env"))

from app.services.conector_oracle import OracleConnector
from app.services.queries_senior import QUERY_ESTRUTURA_COLABORADORES, CARGOS_REJEITADOS_LEGADO
from app.models.models import Unidade, CentroCusto, Cargo, Colaborador, Usuario


def _normalizar_sexo(valor) -> str | None:
    if valor is None or pd.isna(valor):
        return None
    s = str(valor).strip().upper()
    if s in ("M", "MASCULINO", "1"):
        return "M"
    if s in ("F", "FEMININO", "2"):
        return "F"
    return s[:10] if s else None


def _limpar_cpf(valor) -> str | None:
    if valor is None or pd.isna(valor):
        return None
    digitos = "".join(filter(str.isdigit, str(valor)))
    return digitos.zfill(11) if digitos else None


class ETLEstruturaSenior:
    def __init__(self):
        self.oracle = OracleConnector()
        engine_pg = create_engine(os.getenv("DATABASE_URL"), pool_pre_ping=True)
        self.Session = sessionmaker(bind=engine_pg)

    def _garantir_usuario_root(self, session):
        

        root_cracha = os.getenv("ROOT_CRACHA", "").strip().strip("'\"")
        root_senha = os.getenv("ROOT_SENHA", "").strip().strip("'\"")

        if not root_cracha or not root_senha:
            print("⚠️ [ROOT] Variáveis ROOT_CRACHA ou ROOT_SENHA não definidas no .env. Pulando criação.")
            return

        colab_root = session.query(Colaborador).filter_by(cracha=root_cracha).first()
        if not colab_root:
            print(f"⚠️ [ROOT] Colaborador com crachá '{root_cracha}' não encontrado na base.")
            return

        usuario_root = session.query(Usuario).filter_by(colaborador_id=colab_root.id).first()

        if usuario_root:
            usuario_root.role = "ROOT"
            usuario_root.ativo = True
            # Só atualiza o hash se ainda não tiver senha ou se a senha atual não bater com o .env
            if not usuario_root.senha_hash or not check_password_hash(usuario_root.senha_hash, root_senha):
                usuario_root.senha_hash = generate_password_hash(root_senha)
                print(f"🔑 [ROOT] Senha do usuário ROOT sincronizada com .env para: {colab_root.nome} (Crachá: {root_cracha})")
            else:
                print(f"🔑 [ROOT] Usuário ROOT verificado: {colab_root.nome} (Crachá: {root_cracha})")
        else:
            novo_root = Usuario(
                colaborador_id=colab_root.id,
                senha_hash=generate_password_hash(root_senha),
                role="ROOT",
                ativo=True,
            )
            session.add(novo_root)
            print(f"🔑 [ROOT] Usuário ROOT criado com sucesso: {colab_root.nome} (Crachá: {root_cracha})")

    def executar(self):
        inicio = datetime.now()
        print(f"🚀 [ETL ESTRUTURA] Iniciando carga às {inicio.strftime('%H:%M:%S')}...")

        if not self.oracle.conectar():
            raise RuntimeError("Falha ao conectar no Oracle Senior.")

        df = self.oracle.executar_query(QUERY_ESTRUTURA_COLABORADORES)
        self.oracle.fechar_conexao()

        if df.empty:
            print("⚠️ Nenhum colaborador retornado do Senior.")
            return

        df.columns = [str(c).lower().strip() for c in df.columns]
        df["data_nascimento"] = pd.to_datetime(df["data_nascimento"], errors="coerce").dt.date

        df["codigo_cargo_limpo"] = df["codigo_cargo"].astype(str).str.strip()
        df = df[~df["codigo_cargo_limpo"].isin(CARGOS_REJEITADOS_LEGADO)]

        if df.empty:
            print("⚠️ Nenhum colaborador elegível após filtrar CARGOS_REJEITADOS_LEGADO.")
            return

        session = self.Session()
        try:
            with session.no_autoflush:
                # 1. UNIDADES
                map_unidades = {
                    str(u.codigo_unidade).strip(): u
                    for u in session.query(Unidade).all()
                    if u.codigo_unidade
                }
                for _, row in df[["codigo_unidade", "nome_unidade"]].dropna().iterrows():
                    cod = str(row["codigo_unidade"]).strip()
                    nome = str(row["nome_unidade"]).strip()
                    if not cod:
                        continue
                    if cod not in map_unidades:
                        u = Unidade(codigo_unidade=cod, nome=nome, ativo=True)
                        session.add(u)
                        map_unidades[cod] = u
                    elif map_unidades[cod].nome != nome:
                        map_unidades[cod].nome = nome
                session.flush()

                # 2. CENTROS DE CUSTO
                map_ccs = {
                    str(cc.codigo_cc).strip(): cc
                    for cc in session.query(CentroCusto).all()
                    if cc.codigo_cc
                }
                for _, row in df[["codigo_cc", "nome_cc", "codigo_unidade"]].dropna().iterrows():
                    cod_cc = str(row["codigo_cc"]).strip()
                    nome_cc = str(row["nome_cc"]).strip()
                    unidade_obj = map_unidades.get(str(row["codigo_unidade"]).strip())
                    if not cod_cc or not unidade_obj:
                        continue
                    if cod_cc not in map_ccs:
                        cc = CentroCusto(codigo_cc=cod_cc, nome=nome_cc, unidade_id=unidade_obj.id, ativo=True)
                        session.add(cc)
                        map_ccs[cod_cc] = cc
                    else:
                        if map_ccs[cod_cc].nome != nome_cc:
                            map_ccs[cod_cc].nome = nome_cc
                        if map_ccs[cod_cc].unidade_id != unidade_obj.id:
                            map_ccs[cod_cc].unidade_id = unidade_obj.id
                session.flush()

                # 3. CARGOS
                cargos_upsert = {}
                for _, row in df[["codigo_cargo_limpo", "titulo_cargo"]].dropna().iterrows():
                    cod_car = str(row["codigo_cargo_limpo"]).strip()
                    if not cod_car or cod_car in CARGOS_REJEITADOS_LEGADO:
                        continue
                    cargos_upsert[cod_car] = str(row["titulo_cargo"]).strip()

                if cargos_upsert:
                    valores_cargos = [{"codigo_cargo": k, "titulo": v} for k, v in cargos_upsert.items()]
                    stmt_cargo = pg_insert(Cargo.__table__).values(valores_cargos)
                    stmt_cargo = stmt_cargo.on_conflict_do_update(
                        index_elements=["codigo_cargo"],
                        set_={"titulo": stmt_cargo.excluded.titulo},
                    )
                    session.execute(stmt_cargo)
                    session.flush()

                map_cargos = {
                    str(c.codigo_cargo).strip(): c
                    for c in session.query(Cargo).all()
                    if c.codigo_cargo
                }

                # 4. COLABORADORES (Diff real)
                todos_colabs = session.query(Colaborador).all()
                colabs_por_cpf = {}
                colabs_por_cracha = {}
                for c in todos_colabs:
                    cpf_norm = _limpar_cpf(c.cpf)
                    if cpf_norm:
                        colabs_por_cpf[cpf_norm] = c
                    if c.cracha:
                        colabs_por_cracha[str(c.cracha).strip()] = c

                df["cpf_limpo"] = df["cpf"].apply(_limpar_cpf)
                df_colabs = df.dropna(subset=["cpf_limpo"]).drop_duplicates(subset=["cpf_limpo"])

                cpfs_ativos_senior = set()
                inseridos, atualizados, inalterados = 0, 0, 0

                for _, row in df_colabs.iterrows():
                    cod_car = str(row["codigo_cargo_limpo"]).strip()
                    if cod_car in CARGOS_REJEITADOS_LEGADO:
                        continue

                    cpf = row["cpf_limpo"]
                    cracha = str(row["cracha"]).strip() if pd.notna(row["cracha"]) else None
                    dt_nasc = row["data_nascimento"]
                    cc_obj = map_ccs.get(str(row["codigo_cc"]).strip())
                    cargo_obj = map_cargos.get(cod_car)

                    if not cpf or not cracha or pd.isna(dt_nasc) or not cc_obj or not cargo_obj:
                        continue

                    sexo_val = _normalizar_sexo(row["sexo"]) if "sexo" in row else None
                    email_val = str(row["email"]).strip().lower() if pd.notna(row["email"]) and str(row["email"]).strip() else None
                    nome_val = str(row["nome"]).strip()
                    cpfs_ativos_senior.add(cpf)

                    colab_existente = colabs_por_cpf.get(cpf) or colabs_por_cracha.get(cracha)

                    if colab_existente:
                        novo_sexo = sexo_val or colab_existente.sexo
                        novo_email = email_val or colab_existente.email

                        mudou = (
                            colab_existente.cpf != cpf
                            or str(colab_existente.cracha).strip() != cracha
                            or str(colab_existente.nome).strip() != nome_val
                            or colab_existente.sexo != novo_sexo
                            or colab_existente.data_nascimento != dt_nasc
                            or (colab_existente.email or None) != novo_email
                            or colab_existente.cargo_id != cargo_obj.id
                            or colab_existente.centro_custo_id != cc_obj.id
                            or colab_existente.ativo is not True
                        )

                        colabs_por_cpf[cpf] = colab_existente
                        colabs_por_cracha[cracha] = colab_existente

                        if mudou:
                            colab_existente.cpf = cpf
                            colab_existente.cracha = cracha
                            colab_existente.nome = nome_val
                            colab_existente.sexo = novo_sexo
                            colab_existente.data_nascimento = dt_nasc
                            colab_existente.email = novo_email
                            colab_existente.cargo_id = cargo_obj.id
                            colab_existente.centro_custo_id = cc_obj.id
                            colab_existente.ativo = True
                            atualizados += 1
                        else:
                            inalterados += 1
                    else:
                        novo = Colaborador(
                            cracha=cracha,
                            nome=nome_val,
                            sexo=sexo_val,
                            cpf=cpf,
                            data_nascimento=dt_nasc,
                            email=email_val,
                            cargo_id=cargo_obj.id,
                            centro_custo_id=cc_obj.id,
                            ativo=True,
                        )
                        session.add(novo)
                        colabs_por_cpf[cpf] = novo
                        colabs_por_cracha[cracha] = novo
                        inseridos += 1

                inativados = 0
                for cpf, colab in colabs_por_cpf.items():
                    if cpf not in cpfs_ativos_senior and colab.ativo:
                        colab.ativo = False
                        inativados += 1

                session.flush()

                # 5. GARANTE USUÁRIO ROOT DO .ENV SEM SOBRESCREVER SENHA ALTERADA
                self._garantir_usuario_root(session)

            session.commit()
            duracao = (datetime.now() - inicio).total_seconds()
            print(
                f"✅ [ETL ESTRUTURA] Concluído em {duracao:.2f}s | "
                f"Inseridos: {inseridos} | Atualizados: {atualizados} | "
                f"Inalterados: {inalterados} | Inativados: {inativados}"
            )

        except Exception as e:
            session.rollback()
            print(f"❌ [ETL ESTRUTURA] Erro na carga: {e}")
            raise
        finally:
            session.close()


if __name__ == "__main__":
    ETLEstruturaSenior().executar()
```

### Arquivo: `app/services/etl_faltas.py`
```python
import os
import sys
import pandas as pd
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.dialects.postgresql import insert as pg_insert

# Aponta para a raiz Analise_Hr e carrega o .env de lá
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

load_dotenv(os.path.join(ROOT_DIR, ".env"))

from app.services.conector_oracle import OracleConnector
from app.services.queries_senior import montar_query_faltas, CARGOS_REJEITADOS_LEGADO
from app.models.models import Colaborador, CentroCusto, Cargo, OcorrenciaFalta

FUSO_BRASIL = timezone(timedelta(hours=-3))


class ETLFaltasDiario:
    def __init__(self, dias_retroativos: int = 15):
        self.dias_retroativos = dias_retroativos
        self.oracle = OracleConnector()
        engine_pg = create_engine(os.getenv("DATABASE_URL"), pool_pre_ping=True)
        self.Session = sessionmaker(bind=engine_pg)

    def executar(self):
        inicio = datetime.now(FUSO_BRASIL)
        print(f"🚀 [ETL FALTAS] Buscando faltas dos últimos {self.dias_retroativos} dias (até ontem)...")

        if not self.oracle.conectar():
            raise RuntimeError("Falha ao conectar no Oracle Senior.")

        query = montar_query_faltas(self.dias_retroativos)
        df = self.oracle.executar_query(query)
        self.oracle.fechar_conexao()

        if df.empty:
            print("ℹ️ [ETL FALTAS] Nenhuma falta retornada do Oracle na janela consultada.")
            return

        session = self.Session()
        try:
            with session.no_autoflush:
                # Alinha a data de corte com o horário de Brasília (-03:00)
                hoje_br = datetime.now(FUSO_BRASIL).date()

                cargos_rejeitados_ids = {
                    c.id
                    for c in session.query(Cargo.id, Cargo.codigo_cargo).all()
                    if str(c.codigo_cargo or "").strip() in CARGOS_REJEITADOS_LEGADO
                }

                map_colabs = {
                    str(c.cpf).strip().zfill(11): c
                    for c in session.query(Colaborador).all()
                    if c.cpf and c.cargo_id not in cargos_rejeitados_ids
                }
                map_ccs = {
                    str(cc.codigo_cc).strip(): cc.id
                    for cc in session.query(CentroCusto).all()
                    if cc.codigo_cc
                }

                df.columns = [str(c).lower().strip() for c in df.columns]
                df["data_ocorrencia"] = pd.to_datetime(df["data_ocorrencia"], errors="coerce").dt.date
                df["cpf_limpo"] = df["cpf"].apply(
                    lambda x: "".join(filter(str.isdigit, str(x))).zfill(11)
                    if pd.notna(x) and "".join(filter(str.isdigit, str(x)))
                    else None
                )
                df = df.dropna(subset=["cpf_limpo", "data_ocorrencia"])
                df = df.drop_duplicates(subset=["cpf_limpo", "data_ocorrencia"])

                registros_para_inserir = []
                agora_utc = datetime.now(timezone.utc)
                sem_colaborador = 0

                for _, row in df.iterrows():
                    cpf = row["cpf_limpo"]
                    dt_falta = row["data_ocorrencia"]
                    cod_cc = str(row["codigo_cc"]).strip() if pd.notna(row["codigo_cc"]) else None

                    # Nunca importa ocorrências do dia corrente ou futuras
                    if dt_falta >= hoje_br:
                        continue

                    colab = map_colabs.get(cpf)
                    if not colab:
                        sem_colaborador += 1
                        continue

                    cc_id = map_ccs.get(cod_cc, colab.centro_custo_id)
                    registros_para_inserir.append({
                        "colaborador_id": colab.id,
                        "centro_custo_id": cc_id,
                        "data_ocorrencia": dt_falta,
                        "status": "PENDENTE",
                        "importado_em": agora_utc,
                    })

                inseridas = 0
                if registros_para_inserir:
                    stmt = (
                        pg_insert(OcorrenciaFalta.__table__)
                        .values(registros_para_inserir)
                        .on_conflict_do_nothing(constraint="uq_colaborador_data_falta")
                    )
                    res_ins = session.execute(stmt)
                    inseridas = res_ins.rowcount or 0

                ja_existentes = len(registros_para_inserir) - inseridas

            session.commit()
            duracao = (datetime.now(FUSO_BRASIL) - inicio).total_seconds()
            print(
                f"✅ [ETL FALTAS] Concluído em {duracao:.2f}s | "
                f"Novas inseridas: {inseridas} | Já existentes (mantidas): {ja_existentes} | "
                f"Ignoradas (sem cadastro ativo): {sem_colaborador}"
            )

        except Exception as e:
            session.rollback()
            print(f"❌ [ETL FALTAS] Erro na carga: {e}")
            raise
        finally:
            session.close()


if __name__ == "__main__":
    ETLFaltasDiario(dias_retroativos=15).executar()
```

### Arquivo: `app/services/notificador_email.py`
```python
import base64
import json
import os
import smtplib
import ssl
import urllib.error
import urllib.request
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from io import BytesIO
from dotenv import load_dotenv

# Procura o .env tanto na raiz de Analise_Hr quanto na pasta pai (SuperMerge)
BASE_SERVICES = os.path.dirname(os.path.abspath(__file__))
CANDIDATOS_ENV = [
    os.path.abspath(os.path.join(BASE_SERVICES, '..', '..', '.env')),
    os.path.abspath(os.path.join(BASE_SERVICES, '..', '..', '..', '.env')),
]
for caminho_env in CANDIDATOS_ENV:
    if os.path.exists(caminho_env):
        load_dotenv(dotenv_path=caminho_env, override=False)


def _limpar_env(chave: str, padrao: str = "") -> str:
    val = os.getenv(chave, padrao)
    return str(val).strip().strip('"').strip("'") if val else padrao


class NotificadorEmail:
    def __init__(self):
        self.api_key_brevo = _limpar_env("SENHA_KEY")
        self.email_remetente = _limpar_env("EMAIL_REMETENTE")
        self.smtp_server = _limpar_env("SERVIDOR_BREVO", "smtp-relay.brevo.com")
        self.smtp_port = int(_limpar_env("PORTA_BREVO", "587") or 587)
        self.login_smtp = _limpar_env("LOGIN_SMTP")
        self.nome_remetente = "Análise de Hora Extra - FUNFARME"

    def _disparar_via_api_rest(
        self,
        remetente_final: str,
        to_list: list[dict],
        assunto: str,
        corpo_texto: str,
        corpo_html: str | None,
        anexo=None,
        nome_anexo: str | None = None,
    ) -> tuple[bool, str | None]:
        url = "https://api.brevo.com/v3/smtp/email"
        headers = {
            "accept": "application/json",
            "content-type": "application/json",
            "api-key": self.api_key_brevo,
            "user-agent": "FUNFARME-AnaliseHoraExtra/1.0",
        }

        payload = {
            "sender": {"name": self.nome_remetente, "email": remetente_final},
            "to": to_list,
            "subject": assunto,
        }
        if corpo_html:
            payload["htmlContent"] = corpo_html
        if corpo_texto:
            payload["textContent"] = corpo_texto

        if anexo and nome_anexo:
            if isinstance(anexo, BytesIO):
                anexo.seek(0)
                conteudo_bytes = anexo.read()
                anexo.seek(0)
            elif isinstance(anexo, bytes):
                conteudo_bytes = anexo
            else:
                conteudo_bytes = str(anexo).encode("utf-8")

            payload["attachment"] = [
                {"name": nome_anexo, "content": base64.b64encode(conteudo_bytes).decode("utf-8")}
            ]

        # Contexto SSL compatível com redes corporativas Windows
        ctx_ssl = ssl.create_default_context()
        try:
            import certifi
            ctx_ssl.load_verify_locations(certifi.where())
        except Exception:
            ctx_ssl.check_hostname = False
            ctx_ssl.verify_mode = ssl.CERT_NONE

        try:
            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(url, data=data, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=15, context=ctx_ssl) as response:
                resp_body = response.read().decode("utf-8", errors="ignore")
                if response.status in (200, 201, 202):
                    print(f"✅ [BREVO API] E-mail enviado com sucesso! {resp_body}")
                    return True, None
                return False, f"API HTTP {response.status}: {resp_body}"
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="ignore") if e.fp else str(e)
            return False, f"API HTTP {e.code}: {body}"
        except Exception as e:
            return False, f"API Erro: {e}"

    def _disparar_via_smtp(
        self,
        remetente_final: str,
        destinatarios: list[str],
        assunto: str,
        corpo_texto: str,
        corpo_html: str | None,
        anexo=None,
        nome_anexo: str | None = None,
    ) -> tuple[bool, str | None]:
        if not self.login_smtp or not self.api_key_brevo:
            return False, "LOGIN_SMTP ou SENHA_KEY ausentes para envio SMTP."

        msg = MIMEMultipart("alternative")
        msg["Subject"] = assunto
        msg["From"] = f"{self.nome_remetente} <{remetente_final}>"
        msg["To"] = ", ".join(destinatarios)

        if corpo_texto:
            msg.attach(MIMEText(corpo_texto, "plain", "utf-8"))
        if corpo_html:
            msg.attach(MIMEText(corpo_html, "html", "utf-8"))

        if anexo and nome_anexo:
            if isinstance(anexo, BytesIO):
                anexo.seek(0)
                conteudo_bytes = anexo.read()
                anexo.seek(0)
            elif isinstance(anexo, bytes):
                conteudo_bytes = anexo
            else:
                conteudo_bytes = str(anexo).encode("utf-8")
            part = MIMEApplication(conteudo_bytes, Name=nome_anexo)
            part["Content-Disposition"] = f'attachment; filename="{nome_anexo}"'
            msg.attach(part)

        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port, timeout=15) as server:
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(self.login_smtp, self.api_key_brevo)
                server.sendmail(remetente_final, destinatarios, msg.as_string())
            print("✅ [BREVO SMTP] E-mail enviado com sucesso via SMTP!")
            return True, None
        except Exception as e:
            return False, f"SMTP Erro: {e}"

    def disparar(
        self,
        destinatarios,
        assunto: str,
        corpo_texto: str = "",
        corpo_html: str = None,
        remetente: str = None,
        anexo=None,
        nome_anexo: str = None,
    ) -> tuple[bool, str | None]:
        remetente_final = (remetente or self.email_remetente or "").strip()

        if not remetente_final:
            erro = "EMAIL_REMETENTE não encontrado no .env."
            print(f"❌ [EMAIL ERROR] {erro}")
            return False, erro

        if not self.api_key_brevo:
            erro = "SENHA_KEY não encontrada no .env."
            print(f"❌ [EMAIL ERROR] {erro}")
            return False, erro

        if isinstance(destinatarios, str):
            destinatarios = [destinatarios]

        dests_limpos = [d.strip() for d in destinatarios if d and d.strip()]
        if not dests_limpos:
            return False, "Nenhum destinatário válido informado."

        to_list = [{"email": d} for d in dests_limpos]

        print(f"📧 [NOTIFICADOR] Enviando de '{remetente_final}' para {dests_limpos}...")

        # 1ª tentativa: API REST v3 HTTPS (Porta 443)
        ok_api, erro_api = self._disparar_via_api_rest(
            remetente_final, to_list, assunto, corpo_texto, corpo_html, anexo, nome_anexo
        )
        if ok_api:
            return True, None

        print(f"⚠️ [NOTIFICADOR] Falha na API REST ({erro_api}). Tentando fallback SMTP...")

        # 2ª tentativa: SMTP Brevo (Porta 587)
        ok_smtp, erro_smtp = self._disparar_via_smtp(
            remetente_final, dests_limpos, assunto, corpo_texto, corpo_html, anexo, nome_anexo
        )
        if ok_smtp:
            return True, None

        erro_final = f"{erro_api} | {erro_smtp}"
        print(f"❌ [NOTIFICADOR] Falha total no envio: {erro_final}")
        return False, erro_final

    def enviar_convite_primeiro_acesso(
        self,
        destinatario: str,
        nome_gestor: str,
        cracha: str,
        codigo_hash: str,
        link_acesso: str,
        dias_validade: int,
        centros_custo: list[str] | None = None,
    ) -> tuple[bool, str | None]:
        assunto = "Convite de Acesso - Análise de Hora Extra | FUNFARME"

        setores_txt = ", ".join(centros_custo) if centros_custo else "Conforme vínculo RH"
        setores_html = "".join(
            f"<li style='margin-bottom: 4px; color: #334155;'>{cc}</li>" for cc in (centros_custo or [])
        )
        bloco_setores_html = (
            f"""
            <div style="margin: 16px 0; padding: 12px 16px; background: #f8fafc; border-radius: 8px; border: 1px solid #e2e8f0;">
                <div style="font-size: 12px; font-weight: bold; color: #64748b; text-transform: uppercase; margin-bottom: 6px;">
                    Centros de Custo Vinculados
                </div>
                <ul style="margin: 0; padding-left: 18px; font-size: 13px;">{setores_html}</ul>
            </div>
            """
            if centros_custo
            else ""
        )

        corpo_texto = (
            f"Olá, {nome_gestor} (Crachá {cracha})!\n\n"
            f"Seu convite de acesso ao sistema Análise de Hora Extra - FUNFARME foi gerado "
            f"(válido por {dias_validade} dias).\n\n"
            f"Código de Ativação: {codigo_hash}\n"
            f"Link de Primeiro Acesso: {link_acesso}\n"
            f"Setores vinculados: {setores_txt}\n"
        )

        corpo_html = f"""
        <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Arial, sans-serif; background-color: #f1f5f9; padding: 28px 16px;">
            <div style="max-width: 540px; margin: 0 auto; background: #ffffff; border-radius: 14px; overflow: hidden; border: 1px solid #e2e8f0; box-shadow: 0 4px 16px rgba(15, 23, 42, 0.06);">
                <div style="background: linear-gradient(135deg, #1e3a8a, #172554); padding: 22px 28px; color: #ffffff;">
                    <h2 style="margin: 0; font-size: 18px; letter-spacing: -0.2px;">Análise de Hora Extra • FUNFARME</h2>
                    <p style="margin: 4px 0 0 0; font-size: 13px; color: #bfdbfe;">Ativação de Acesso do Gestor</p>
                </div>

                <div style="padding: 26px 28px; color: #0f172a;">
                    <p style="margin-top: 0; font-size: 14px; color: #334155;">
                        Olá, <strong>{nome_gestor}</strong> (Crachá <strong>{cracha}</strong>).
                    </p>
                    <p style="font-size: 14px; color: #334155; line-height: 1.5;">
                        Seu convite de acesso foi emitido pelo RH e é válido por <strong>{dias_validade} dias</strong>.
                        Utilize o código abaixo para cadastrar sua senha:
                    </p>

                    <div style="background: #eff6ff; border: 1.5px dashed #1e3a8a; border-radius: 10px; padding: 16px; text-align: center; margin: 20px 0;">
                        <div style="font-size: 11px; font-weight: bold; color: #1e3a8a; text-transform: uppercase; letter-spacing: 0.8px; margin-bottom: 6px;">
                            Código do Convite
                        </div>
                        <span style="font-family: monospace; font-size: 24px; font-weight: 800; letter-spacing: 3px; color: #1e3a8a;">
                            {codigo_hash}
                        </span>
                    </div>

                    {bloco_setores_html}

                    <div style="text-align: center; margin: 24px 0 18px 0;">
                        <a href="{link_acesso}" style="background-color: #1e3a8a; color: #ffffff; text-decoration: none; padding: 13px 26px; border-radius: 10px; font-weight: 700; font-size: 14px; display: inline-block;">
                            Ativar Primeiro Acesso
                        </a>
                    </div>

                    <p style="font-size: 12px; color: #64748b; margin-bottom: 0; word-break: break-all;">
                        Caso o botão não funcione, copie e cole no navegador:<br>
                        <a href="{link_acesso}" style="color: #0284c7;">{link_acesso}</a>
                    </p>
                </div>
            </div>
        </div>
        """

        return self.disparar(
            destinatarios=destinatario,
            assunto=assunto,
            corpo_texto=corpo_texto,
            corpo_html=corpo_html,
        )
```

### Arquivo: `app/services/permissoes_service.py`
```python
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
```

### Arquivo: `app/services/queries_senior.py`
```python
import re 


CARGOS_REJEITADOS_LEGADO = {
    '1013', '11', '1159', '1161', '12', '125', '135', '137', '156', '157',
    '158', '161', '162', '171', '172', '173', '174', '175', '176', '177',
    '178', '179', '180', '181', '182', '184', '194', '20', '244', '245',
    '246', '247', '248', '249', '251', '257', '258', '259', '260', '261',
    '262', '263', '264', '265', '267', '269', '270', '271', '273', '274',
    '279', '280', '282', '283', '286', '287', '288', '291', '294', '295',
    '297', '298', '300', '301', '307', '308', '309', '310', '311', '312',
    '313', '314', '316', '317', '319', '322', '323', '326', '348', '349',
    '359', '400', '453', '48', '49', '497', '499', '50', '51', '518',
    '519', '52', '520', '53', '530', '54', '55', '56', '57', '600',
    '601', '602', '66', '666', '789', '799', '8020', '8026', '807', '808',
    '809', '823', '837', '840', '857', '858', '875', '9000', '9042', '910',
    '921', '933', '934', '935', '936', '940', '943', '944', '945', '948',
    '953', '954', '955', '956', '957', '958', '959', '960', '961', '962',
    '963', '964', '965', '968', '975', '976', '977', '978', '979', '980',
    '981', '982', '983', '984', '985', '987', '988', '989', '993', '994',
    '995', '996', '997', '998', '5001'
}

_CARGOS_REJEITADOS_SQL = ", ".join(f"'{c}'" for c in sorted(CARGOS_REJEITADOS_LEGADO))

QUERY_ESTRUTURA_COLABORADORES = f"""
SELECT
    TRIM(TO_CHAR(fil.codfil))           AS codigo_unidade,
    TRIM(fil.nomfil)                    AS nome_unidade,
    TRIM(TO_CHAR(ccu.codccu))           AS codigo_cc,
    TRIM(ccu.nomccu)                    AS nome_cc,
    TRIM(TO_CHAR(car.codcar))           AS codigo_cargo,
    TRIM(car.titred)                    AS titulo_cargo,
    TRIM(TO_CHAR(fun.numcad))           AS cracha,
    TRIM(fun.nomfun)                    AS nome,
    TRIM(fun.tipsex)                    AS sexo,
    LPAD(TO_CHAR(fun.numcpf), 11, '0')  AS cpf,
    TRUNC(fun.datnas)                   AS data_nascimento,
    TRIM(cpl.emacom)                    AS email
FROM R034FUN fun
INNER JOIN R030FIL fil ON fil.numemp = fun.numemp AND fil.codfil = fun.codfil
INNER JOIN R018CCU ccu ON ccu.numemp = fun.numemp AND ccu.codccu = fun.codccu
INNER JOIN R024CAR car ON car.estcar = fun.estcar AND car.codcar = fun.codcar
LEFT JOIN R034CPL cpl  ON cpl.numemp = fun.numemp AND cpl.tipcol = fun.tipcol AND cpl.numcad = fun.numcad
WHERE fun.tipcol = 1
  AND fun.numemp = 1
  AND fun.sitafa NOT IN (7, 17, 427, 16, 422)
  AND TRIM(TO_CHAR(car.codcar)) NOT IN ({_CARGOS_REJEITADOS_SQL})
"""


def montar_query_faltas(dias_retroativos: int = 15) -> str:
    dias = int(dias_retroativos)
    return f"""
    SELECT
        TRIM(TO_CHAR(f.numcad))             AS cracha,
        LPAD(TO_CHAR(f.numcpf), 11, '0')    AS cpf,
        TRIM(TO_CHAR(f.codccu))             AS codigo_cc,
        TRUNC(s.datapu)                     AS data_ocorrencia
    FROM R066SIT s
    INNER JOIN R034FUN f
        ON f.numemp = s.numemp
       AND f.tipcol = s.tipcol
       AND f.numcad = s.numcad
    WHERE f.tipcol = 1
      AND f.numemp = 1
      AND f.sitafa NOT IN (7, 17, 427, 16, 422)
      AND s.codsit IN (15, 65, 135)
      AND TRIM(TO_CHAR(f.codcar)) NOT IN ({_CARGOS_REJEITADOS_SQL})
      AND TRUNC(s.datapu) >= TRUNC(SYSDATE) - {dias}
      AND TRUNC(s.datapu) < TRUNC(SYSDATE)
    GROUP BY
        TRIM(TO_CHAR(f.numcad)),
        LPAD(TO_CHAR(f.numcpf), 11, '0'),
        TRIM(TO_CHAR(f.codccu)),
        TRUNC(s.datapu)
    """


PALAVRAS_PROIBIDAS_SQL = re.compile(
    r'\b(INSERT|UPDATE|DELETE|DROP|ALTER|TRUNCATE|CREATE|REPLACE|GRANT|REVOKE|COPY|VACUUM|CALL|DO|EXECUTE|MERGE)\b',
    re.IGNORECASE
)



LISTA_PLANTAO_ADM = {
    "Ana Paula Augusto Valverde",
    "Débora Augusto Valverde",
    "Janaina Souza de Lima",
    "Kátia Luciana Franca Pereira",
    "Rafaela Marqui",
    "Suzilene Ribeiro",
    "Juliane Cristina Souza Ferraroni",
}

LISTA_COORDENACAO = [
    "Rafaela Marqui",
    "Ana Paula Valverde",
    "Bruna Barozzi",
    "Débora Valverde",
    "Paula Vasconcelos",
    "Angelica Botozzo",
    "Daniele Pontão",
    "Gedalia Pettinelli",
    "Samantha Melara",
    "Cleber Candido",
]

CONDUTAS_SEED_INICIAL = [
    ('REDIVISAO_INTERNA', 'Redivisão Interna', 'NENHUM', 1),
    ('REMANEJAMENTO_SETORES', 'Remanejamento entre Setores', 'SETORES_ORIGEM', 2),
    ('LIBERADO_HORA_EXTRA', 'Liberado Hora Extra', 'NENHUM', 3),
    ('CANCELAMENTO_EMPRESTIMO', 'Cancelamento de Empréstimo', 'NENHUM', 4),
    ('OUTROS', 'Outros', 'TEXTO_LIVRE', 5),
]
```

### Arquivo: `app/services/scheduler_service.py`
```python
import os
import sys
import io
import json
import time
import threading
from collections import deque
from datetime import datetime, timedelta

from app.services.etl_estrutura import ETLEstruturaSenior
from app.services.etl_faltas import ETLFaltasDiario
from app.services.etl_censo_local import executar_sincronizacao_censo, PASTA_CENSO

DIR_SERVICES = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE_PATH = os.path.join(DIR_SERVICES, "agendamentos_config.json")
LOCK_FILE_PATH = os.path.join(DIR_SERVICES, ".scheduler.lock")

TERMINAL_LOGS = deque(maxlen=400)
_LOG_LOCK = threading.Lock()
_LOG_SEQ = 0
_SCHEDULER_INICIADO = False
_LOCK_FD = None

# Locks de concorrência
_STATE_LOCK = threading.RLock()
_ETL_EXECUTION_LOCK = threading.Lock()

_REAL_STDOUT = sys.__stdout__ if sys.__stdout__ is not None else sys.stdout


def registrar_log(mensagem: str, nivel: str = "INFO", origem: str = "SYSTEM"):
    """Registra uma linha no terminal web e escreve direto no stdout físico (sem recursão)."""
    global _LOG_SEQ
    ts = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    texto = str(mensagem).rstrip()
    if not texto:
        return
    with _LOG_LOCK:
        _LOG_SEQ += 1
        TERMINAL_LOGS.append({
            "id": _LOG_SEQ,
            "ts": ts,
            "nivel": nivel.upper(),
            "origem": origem.upper(),
            "mensagem": texto,
        })
    if _REAL_STDOUT:
        _REAL_STDOUT.write(f"[{ts}] [{origem.upper()}] {texto}\n")
        _REAL_STDOUT.flush()


class _ThreadStreamCaptor(io.TextIOBase):
    """Captura prints apenas da thread do ETL em execução; outras threads passam direto."""
    def __init__(self, origem: str, fallback_stream, target_thread_id: int):
        self.origem = origem
        self.fallback_stream = fallback_stream
        self.target_thread_id = target_thread_id
        self._buffer = ""

    def write(self, s):
        if threading.get_ident() != self.target_thread_id:
            if self.fallback_stream:
                self.fallback_stream.write(s)
            return len(s)

        self._buffer += s
        while "\n" in self._buffer:
            linha, self._buffer = self._buffer.split("\n", 1)
            if linha.strip():
                nivel = "ERROR" if ("erro" in linha.lower() or "exception" in linha.lower() or "falha" in linha.lower()) else "INFO"
                registrar_log(linha, nivel=nivel, origem=self.origem)
        return len(s)

    def flush(self):
        if threading.get_ident() == self.target_thread_id and self._buffer.strip():
            registrar_log(self._buffer.strip(), nivel="INFO", origem=self.origem)
            self._buffer = ""
        if self.fallback_stream:
            self.fallback_stream.flush()


def _executar_com_captura(task_key: str, label: str, fn):
    if AGENDADORES[task_key]["executando"]:
        registrar_log(f"Tarefa '{label}' já está em execução.", nivel="WARN", origem=task_key)
        return {"sucesso": False, "mensagem": f"{label} já está em execução."}

    if _ETL_EXECUTION_LOCK.locked():
        registrar_log(f"Aguardando outro serviço finalizar antes de iniciar '{label}'...", nivel="WARN", origem=task_key)

    with _ETL_EXECUTION_LOCK:
        AGENDADORES[task_key]["executando"] = True
        AGENDADORES[task_key]["inicio_execucao"] = datetime.now()
        inicio = datetime.now()
        registrar_log(f"Iniciando {label}...", nivel="INFO", origem=task_key)

        tid = threading.get_ident()
        old_stdout, old_stderr = sys.stdout, sys.stderr
        captor_out = _ThreadStreamCaptor(task_key, old_stdout, tid)
        captor_err = _ThreadStreamCaptor(task_key, old_stderr, tid)
        sys.stdout, sys.stderr = captor_out, captor_err

        try:
            fn()
            captor_out.flush()
            captor_err.flush()
            duracao = round((datetime.now() - inicio).total_seconds(), 2)
            with _STATE_LOCK:
                AGENDADORES[task_key]["ultima_execucao"] = datetime.now()
            registrar_log(f"{label} concluída com sucesso em {duracao}s.", nivel="SUCCESS", origem=task_key)
            return {"sucesso": True, "mensagem": f"{label} concluída em {duracao}s!"}
        except Exception as e:
            captor_out.flush()
            captor_err.flush()
            registrar_log(f"Falha em {label}: {str(e)}", nivel="ERROR", origem=task_key)
            return {"sucesso": False, "mensagem": f"Erro em {label}: {str(e)}"}
        finally:
            sys.stdout, sys.stderr = old_stdout, old_stderr
            AGENDADORES[task_key]["executando"] = False
            AGENDADORES[task_key]["inicio_execucao"] = None


def executar_task_faltas():
    return _executar_com_captura(
        "faltas",
        "Carga Diária de Ocorrências (D-15)",
        lambda: ETLFaltasDiario(dias_retroativos=15).executar()
    )


def executar_task_estrutura():
    return _executar_com_captura(
        "estrutura",
        "Carga de Estrutura e Colaboradores",
        lambda: ETLEstruturaSenior().executar()
    )


def executar_task_censo():
    return _executar_com_captura(
        "censo",
        "Sincronização Censo Internação MV",
        executar_sincronizacao_censo
    )


MAPA_FUNCOES = {
    "faltas": executar_task_faltas,
    "estrutura": executar_task_estrutura,
    "censo": executar_task_censo,
}

AGENDADORES = {
    "faltas": {
        "nome": "Carga Diária (Ocorrências D-15)",
        "ativo": False,
        "executando": False,
        "inicio_execucao": None,
        "intervalo_horas": 2.0,
        "proxima_execucao": None,
        "ultima_execucao": None,
        "thread": None,
    },
    "estrutura": {
        "nome": "Carga de Estrutura e Colaboradores",
        "ativo": False,
        "executando": False,
        "inicio_execucao": None,
        "intervalo_horas": 24.0,
        "proxima_execucao": None,
        "ultima_execucao": None,
        "thread": None,
    },
    "censo": {
        "nome": "Censo Internação MV (E:\\Progress10\\TEMP)",
        "ativo": False,
        "executando": False,
        "inicio_execucao": None,
        "intervalo_horas": 0.5,
        "proxima_execucao": None,
        "ultima_execucao": None,
        "thread": None,
    },
}


def salvar_agendamentos_disco():
    """Grava o estado atual dos agendadores de forma atômica no JSON."""
    with _STATE_LOCK:
        dados = {}
        for task, info in AGENDADORES.items():
            ativo = bool(info["ativo"])
            dados[task] = {
                "ativo": ativo,
                "intervalo_horas": float(info["intervalo_horas"]),
                "proxima_execucao": (
                    info["proxima_execucao"].isoformat()
                    if (ativo and info["proxima_execucao"])
                    else None
                ),
                "ultima_execucao": (
                    info["ultima_execucao"].isoformat()
                    if info["ultima_execucao"]
                    else None
                ),
            }
        try:
            os.makedirs(os.path.dirname(CONFIG_FILE_PATH), exist_ok=True)
            tmp_path = CONFIG_FILE_PATH + ".tmp"
            with open(tmp_path, "w", encoding="utf-8") as f:
                json.dump(dados, f, indent=2, ensure_ascii=False)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp_path, CONFIG_FILE_PATH)
        except Exception as e:
            registrar_log(f"Erro ao salvar agendamentos no disco: {e}", nivel="ERROR", origem="SCHEDULER")


def _agendar_proximo_ciclo_se_ativo(task_name: str):
    """Atualiza proxima_execucao e salva no JSON SOMENTE se a tarefa não foi pausada durante a execução."""
    with _STATE_LOCK:
        if not AGENDADORES[task_name]["ativo"]:
            AGENDADORES[task_name]["proxima_execucao"] = None
            salvar_agendamentos_disco()
            registrar_log(
                f"Tarefa '{task_name}' foi pausada durante a execução. Novo ciclo cancelado.",
                nivel="WARN",
                origem="SCHEDULER"
            )
            return

        nova_proxima = datetime.now() + timedelta(hours=AGENDADORES[task_name]["intervalo_horas"])
        AGENDADORES[task_name]["proxima_execucao"] = nova_proxima
        salvar_agendamentos_disco()
        registrar_log(
            f"Próxima execução de '{task_name}' em {nova_proxima.strftime('%d/%m/%Y %H:%M:%S')}.",
            nivel="INFO",
            origem="SCHEDULER"
        )


def _loop_agendador_tarefa(task_name: str, recuperar_atrasada: bool = False):
    func_target = MAPA_FUNCOES.get(task_name)
    if not func_target:
        return

    if recuperar_atrasada and AGENDADORES[task_name]["ativo"]:
        registrar_log(
            f"[RECUPERAÇÃO AUTOMÁTICA] Horário vencido detectado para '{task_name}'. Executando agora...",
            nivel="WARN",
            origem="SCHEDULER"
        )
        func_target()
        _agendar_proximo_ciclo_se_ativo(task_name)

    while True:
        with _STATE_LOCK:
            ativo = AGENDADORES[task_name]["ativo"]
            proxima = AGENDADORES[task_name]["proxima_execucao"]

        if not ativo:
            break

        if proxima and datetime.now() >= proxima:
            registrar_log(f"Disparando rotina agendada '{task_name}'...", nivel="INFO", origem="SCHEDULER")
            func_target()
            _agendar_proximo_ciclo_se_ativo(task_name)

        time.sleep(1)


def iniciar_agendador_tarefa(task_name: str, intervalo_horas: float, proxima_execucao_existente=None, persistir: bool = True):
    if task_name not in AGENDADORES:
        return {"sucesso": False, "mensagem": f"Tarefa '{task_name}' desconhecida."}

    with _STATE_LOCK:
        if AGENDADORES[task_name]["ativo"]:
            AGENDADORES[task_name]["ativo"] = False

    time.sleep(0.25)

    intervalo_num = float(intervalo_horas)
    if intervalo_num <= 0:
        return {"sucesso": False, "mensagem": "O intervalo deve ser maior que zero."}

    agora = datetime.now()
    recuperar_atrasada = False

    if proxima_execucao_existente and isinstance(proxima_execucao_existente, datetime):
        proxima_dt = proxima_execucao_existente
        if agora >= proxima_dt:
            recuperar_atrasada = True
    else:
        proxima_dt = agora + timedelta(hours=intervalo_num)

    with _STATE_LOCK:
        AGENDADORES[task_name]["intervalo_horas"] = intervalo_num
        AGENDADORES[task_name]["ativo"] = True
        AGENDADORES[task_name]["proxima_execucao"] = proxima_dt

        t = threading.Thread(
            target=_loop_agendador_tarefa,
            args=(task_name, recuperar_atrasada),
            daemon=True
        )
        AGENDADORES[task_name]["thread"] = t
        t.start()

        if persistir:
            salvar_agendamentos_disco()
            registrar_log(
                f"Agendamento '{task_name}' ativado a cada {intervalo_num}h (próxima: {proxima_dt.strftime('%d/%m/%Y %H:%M:%S')}).",
                nivel="SUCCESS",
                origem="SCHEDULER"
            )

    return {
        "sucesso": True,
        "mensagem": f"Agendador de '{task_name}' ativado a cada {intervalo_num}h!",
        "proxima_execucao": proxima_dt.strftime("%d/%m/%Y %H:%M:%S"),
    }


def parar_agendador_tarefa(task_name: str):
    if task_name not in AGENDADORES:
        return {"sucesso": False, "mensagem": "Tarefa não encontrada."}

    with _STATE_LOCK:
        AGENDADORES[task_name]["ativo"] = False
        AGENDADORES[task_name]["proxima_execucao"] = None
        salvar_agendamentos_disco()

    registrar_log(f"Agendamento '{task_name}' pausado e salvo como inativo.", nivel="WARN", origem="SCHEDULER")
    return {"sucesso": True, "mensagem": f"Agendamento de '{task_name}' pausado com sucesso."}


def obter_status_agendadores():
    status = {}
    agora = datetime.now()
    with _STATE_LOCK:
        for task_name, info in AGENDADORES.items():
            tempo_restante_seg = 0
            executando_ha_seg = 0
            proxima_str = None
            ultima_str = info["ultima_execucao"].strftime("%d/%m/%Y %H:%M:%S") if info["ultima_execucao"] else None

            if info["executando"] and info.get("inicio_execucao"):
                executando_ha_seg = max(0, int((agora - info["inicio_execucao"]).total_seconds()))

            if info["ativo"] and info["proxima_execucao"]:
                delta = (info["proxima_execucao"] - agora).total_seconds()
                tempo_restante_seg = max(0, int(delta))
                proxima_str = info["proxima_execucao"].strftime("%d/%m/%Y %H:%M:%S")

            status[task_name] = {
                "nome": info["nome"],
                "ativo": info["ativo"],
                "executando": info["executando"],
                "executando_ha_segundos": executando_ha_seg,
                "intervalo_horas": info["intervalo_horas"],
                "proxima_execucao": proxima_str,
                "ultima_execucao": ultima_str,
                "tempo_restante_segundos": tempo_restante_seg,
            }
    return status


def obter_logs_terminal(after_id: int = 0):
    with _LOG_LOCK:
        itens = [item for item in TERMINAL_LOGS if item["id"] > after_id]
        ultimo_id = _LOG_SEQ
    return {"logs": itens, "ultimo_id": ultimo_id}


def limpar_logs_terminal():
    with _LOG_LOCK:
        TERMINAL_LOGS.clear()
    registrar_log("Terminal limpo pelo operador.", nivel="INFO", origem="SYSTEM")


def _adquirir_lock_processo() -> bool:
    """Garante apenas 1 instância do scheduler ativa no Windows (msvcrt) e Linux (fcntl)."""
    global _LOCK_FD
    try:
        os.makedirs(os.path.dirname(LOCK_FILE_PATH), exist_ok=True)
        fp = open(LOCK_FILE_PATH, "w")
        try:
            import fcntl
            fcntl.flock(fp.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except ImportError:
            import msvcrt
            msvcrt.locking(fp.fileno(), msvcrt.LK_NBLCK, 1)
        _LOCK_FD = fp
        return True
    except OSError:
        return False


def inicializar_scheduler_com_recuperacao():
    global _SCHEDULER_INICIADO
    if _SCHEDULER_INICIADO:
        return
    _SCHEDULER_INICIADO = True

    if os.environ.get("WERKZEUG_RUN_MAIN") == "false":
        return

    if not _adquirir_lock_processo():
        return

    registrar_log("Serviço de Agendamento & Recuperação inicializado.", nivel="INFO", origem="SCHEDULER")

    dados = {}
    if os.path.exists(CONFIG_FILE_PATH):
        try:
            with open(CONFIG_FILE_PATH, "r", encoding="utf-8") as f:
                dados = json.load(f)
        except Exception as e:
            registrar_log(f"Erro ao ler agendamentos_config.json: {e}", nivel="ERROR", origem="SCHEDULER")

    # Se a pasta local E:\Progress10\TEMP existir e 'censo' ainda não estiver no JSON, inicia ativo a cada 0.5h (30 min)
    if "censo" not in dados and os.path.isdir(PASTA_CENSO):
        dados["censo"] = {
            "ativo": True,
            "intervalo_horas": 0.5,
            "proxima_execucao": datetime.now().isoformat(),
            "ultima_execucao": None,
        }

    for task_name, info in dados.items():
        if task_name not in AGENDADORES:
            continue

        with _STATE_LOCK:
            AGENDADORES[task_name]["intervalo_horas"] = float(
                info.get("intervalo_horas", AGENDADORES[task_name]["intervalo_horas"])
            )
            ultima_str = info.get("ultima_execucao")
            if ultima_str:
                try:
                    AGENDADORES[task_name]["ultima_execucao"] = datetime.fromisoformat(ultima_str)
                except Exception:
                    pass

        if info.get("ativo") is True:
            # Se o diretório local do censo não existir (ex: ambiente Render), não ativa o loop local
            if task_name == "censo" and not os.path.isdir(PASTA_CENSO):
                registrar_log(
                    f"Diretório '{PASTA_CENSO}' indisponível neste host. Censo aguardará envio via API externa.",
                    nivel="INFO",
                    origem="SCHEDULER"
                )
                continue

            intervalo = float(info.get("intervalo_horas", AGENDADORES[task_name]["intervalo_horas"]))
            proxima_str = info.get("proxima_execucao")
            proxima_dt = None
            if proxima_str:
                try:
                    proxima_dt = datetime.fromisoformat(proxima_str)
                except Exception:
                    proxima_dt = None

            iniciar_agendador_tarefa(
                task_name=task_name,
                intervalo_horas=intervalo,
                proxima_execucao_existente=proxima_dt,
                persistir=False,
            )
        else:
            with _STATE_LOCK:
                AGENDADORES[task_name]["ativo"] = False
                AGENDADORES[task_name]["proxima_execucao"] = None
            registrar_log(f"Tarefa '{task_name}' carregada como PAUSADA.", nivel="INFO", origem="SCHEDULER")

    salvar_agendamentos_disco()


inicializar_scheduler_com_recuperacao()
```

### Arquivo: `app/services/transacao_service.py`
```python
from contextlib import contextmanager
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session


class TransacaoService:
    """
    Gestor centralizado de transações ACID para o SQLAlchemy.
    Garante commit automático em sucesso, rollback em erro e suporte a SAVEPOINT.
    """

    @staticmethod
    @contextmanager
    def gerenciar(db_session: Session, nested: bool = False):
        if nested or db_session.in_transaction():
            transacao = db_session.begin_nested()
        else:
            transacao = db_session.begin()

        try:
            yield db_session
            if transacao.is_active:
                db_session.commit()
        except SQLAlchemyError as e:
            if transacao.is_active:
                db_session.rollback()
            print(f"❌ [TRANSAÇÃO - SQL ERROR] Rollback executado: {e}")
            raise
        except Exception as e:
            if transacao.is_active:
                db_session.rollback()
            print(f"❌ [TRANSAÇÃO - ERRO] Rollback executado: {e}")
            raise
```

### Arquivo: `app/views/__init__.py`
```python
# (Arquivo vazio)
```

### Arquivo: `run.py`
```python
import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    # use_reloader=False impede o watchdog de reiniciar o Flask ao tocar nos arquivos do .venv
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        debug=True,
        use_reloader=False,
    )
```
