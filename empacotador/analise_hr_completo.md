# Contexto do Projeto: Analise_Hr (Completo)
- **Gerado em:** 04/12/2026 09:39
- **Total de arquivos:** 63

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
        └── queries_senior.py
        └── scheduler_service.py
        └── transacao_service.py
    ├── views/
        └── __init__.py
        ├── css/
            └── analise_he.css
            └── convite.css
            └── dashboard_powerbi.css
            └── gestao_perfis.css
            └── integracao_senior.css
            └── mapa_assistencial.css
            └── programacao_assistencial.css
            └── solicitacoes_he.css
            └── visao_global.css
        ├── html/
            └── configuracao_global.html
            └── convite.html
            └── dashboard_powerbi.html
            └── gestao_perfis.html
            └── index.html
            └── integracao_senior.html
            └── login.html
            └── mapa_assistencial.html
            └── primeiro_acesso.html
            └── programacao_assistencial.html
            └── solicitacoes_he.html
            └── visao_global.html
├── migrations/
    └── env.py
    ├── versions/
        └── 00f4c8b5c0dd_descricao_da_sua_mudanca.py
        └── 0b17c4921c72_adicionando_tabela_de_perfils.py
        └── 0c9a5a6472af_adiciona_ausencia_programada_e_.py
        └── 0d0af4141574_tabela_adicionada.py
        └── 1ae9e8d9cf75_adicionando_tabelas_novas.py
        └── 323dd5ffe0b4_ajuste_em_tabelas.py
        └── 33872a169e5d_descricao_da_sua_mudanca.py
        └── 378191399618_adiciona_autorizador_he_nome.py
        └── 45eb2eb5d846_alt.py
        └── 4be20ac9860f_otimizacao_indices_performance.py
        └── 521b26f418fa_adicionado_coluna_de_sexo.py
        └── 53a44ee5501e_noca.py
        └── 71024381f0ae_adiciona_pacientes_colaboradores_.py
        └── 741035e0400a_noca.py
        └── a00e19148b00_add_senha_hash_usuarios.py
        └── acb790bb9203_ajuste_em_tabelas.py
        └── b2d52a06db31_colunas_novas.py
        └── c4e3e7aaa635_descricao_da_sua_mudanca.py
        └── c68163c9383c_adiciona_turno_cobertura_analise_falta.py
        └── c6e5ad53859b_tabelas_da_etapa_1.py
        └── e08f6a1599d7_adicionado_colunas_de_conduta.py
        └── e974ad4309c8_criacao_tabelas.py
        └── f3050fd6d76a_otimizacao_indices_performance.py
        └── fc23e2db44ee_tabela_historico_de_analise.py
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

    return app
```

### Arquivo: `app/controllers/__init__.py`
```python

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

# ---------------------------------------------------------------------------------------------------------------------
from app.models.models import (
    Colaborador, CentroCusto, Cargo, Usuario, UsuarioCentroCusto,
    ConviteAcesso, ConviteCentroCusto, OcorrenciaFalta, AnaliseFalta,
    LogEnvioEmail, HistoricoAnaliseDesfeita,
    CensoInternacaoUnidade, ProgramacaoAssistencial, RemanejamentoAssistencial, LeitoFisicoUnidade,
    CoordenadorSupervisor, MapaAssistencialUnidadeConfig, OcorrenciaCondutaAssistencial,
    CondutaAssistencialCatalogo, AgrupamentoAssistencialUnidade, SolicitacaoHoraExtra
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

        usuario = db.query(Usuario).filter(Usuario.colaborador_id == convite.colaborador_id).first()
        if not usuario:
            usuario = Usuario(
                colaborador_id=convite.colaborador_id,
                senha_hash=generate_password_hash(nova_senha),
                role='GESTOR',
                ativo=True
            )
            db.add(usuario)
            db.flush()
        else:
            usuario.senha_hash = generate_password_hash(nova_senha)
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
        user_row = (
            db.query(
                Usuario.id,
                Usuario.role,
                Usuario.colaborador_id,
            )
            .filter(Usuario.id == int(id_user))
            .first()
        )
        if not user_row:
            return jsonify({'sucesso': False, 'mensagem': 'Usuário não encontrado.'}), 404

        colab_row = (
            db.query(
                Colaborador.nome,
                Colaborador.cracha,
                Colaborador.centro_custo_id,
            )
            .filter(Colaborador.id == user_row.colaborador_id)
            .first()
        )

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

        return jsonify({
            'sucesso': True,
            'perfil': {
                'id': user_row.id,
                'nome': colab_row.nome if colab_row else session.get('usuario_nome'),
                'cracha': colab_row.cracha if colab_row else session.get('cracha'),
                'role': (user_row.role or 'GESTOR').upper(),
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
    perfil = session.get('usuario_perfil')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    todos_ccs = (
        db.query(CentroCusto.id, CentroCusto.codigo_cc, CentroCusto.nome)
        .filter(CentroCusto.ativo.is_(True))
        .order_by(CentroCusto.nome.asc())
        .all()
    )

    meus_cc_ids = [] if perfil == 'ROOT' else _obter_ccs_usuario(db, id_user)
    ccs_vinculados = (
        todos_ccs
        if perfil == 'ROOT'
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
    perfil = session.get('usuario_perfil')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    termo = str(request.args.get('q', '')).strip()[:50]
    if len(termo) < 2:
        return jsonify({'sucesso': True, 'ocorrencias': [], 'faltas': []}), 200

    db = get_db()
    por_colab = OcorrenciaFalta.colaborador_id

    # Contagens e "falta mais recente" calculadas no banco (window functions):
    # uma única consulta, no máximo 15 linhas trafegadas, sem agrupar em Python.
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

    if perfil != 'ROOT':
        # subconsulta no próprio SQL (sem ida extra ao banco para buscar os CCs do usuário)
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
    perfil = session.get('usuario_perfil')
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

        if perfil != 'ROOT':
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
    perfil = session.get('usuario_perfil')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    status_filtro = str(request.args.get('status', 'PENDENTE')).strip().upper()
    if status_filtro not in ('PENDENTE', 'ANALISADA'):
        status_filtro = 'PENDENTE'

    cc_ids = None
    if perfil != 'ROOT':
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
    perfil = session.get('usuario_perfil')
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

    if perfil != 'ROOT':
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
def validar_cracha_colaborador(cracha):
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def visao_global_gestores():
    """Retorna para o ROOT os gestores com contagem de análises feitas e pendentes, e as ocorrências de cada gestor."""
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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

    todos_cc_ids = {
        uc.centro_custo_id
        for u in usuarios
        for uc in u.centros_custo
    }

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
            .order_by(OcorrenciaFalta.data_ocorrencia.desc())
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
    """
    Retorna todas as movimentações ocorridas nos Centros de Custo do gestor
    (incluindo ações feitas pelo próprio gestor ou por outro perfil como ROOT).
    Acessível pelo ROOT ou pelo próprio GESTOR.
    """
    id_logado = session.get('usuario_id')
    perfil_logado = session.get('usuario_perfil')
    if not id_logado:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    if perfil_logado != 'ROOT' and int(id_logado) != int(usuario_id):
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
    perfil = session.get('usuario_perfil')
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

    if perfil != 'ROOT':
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
def listar_centros_custo():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def convites_api():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

    db = get_db()

    if request.method == 'POST':
        data = request.json or {}
        cracha = str(data.get('cracha', '')).strip()
        email_destino = str(data.get('email_destino', '')).strip().lower()
        ccs_ids = data.get('centros_custo_ids', [])
        dias_validade = int(data.get('dias_validade', 7))

        if not cracha:
            return jsonify({'sucesso': False, 'mensagem': 'Informe o crachá do gestor.'}), 400

        if not email_destino or '@' not in email_destino:
            return jsonify({'sucesso': False, 'mensagem': 'Informe um e-mail de destino válido.'}), 400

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
                    f'O crachá {cracha} ({colab.nome}) já possui acesso liberado '
                    f'(Perfil: {usuario_existente.role} • {status_txt}). Gerencie o perfil na aba Gestão de Perfis.'
                )
            }), 409

        if not ccs_ids:
            return jsonify({'sucesso': False, 'mensagem': 'Selecione ao menos um Centro de Custo.'}), 400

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
                'mensagem': f'O crachá {cracha} ({colab.nome}) já possui uma hash DISPONÍVEL. Use o botão Reenviar ou Remover no Histórico.'
            }), 409

        codigo_plain = secrets.token_hex(4).upper()
        codigo_hash = hashlib.sha256(codigo_plain.encode('utf-8')).hexdigest()

        novo_convite = ConviteAcesso(
            codigo_hash=codigo_hash,
            colaborador_id=colab.id,
            email_destino=email_destino,
            status='DISPONIVEL',
            expira_em=datetime.now(timezone.utc) + timedelta(days=dias_validade),
            criado_por_id=session['usuario_id']
        )
        db.add(novo_convite)
        db.flush()

        cc_ids_unicos = [int(cc_id) for cc_id in set(ccs_ids)]
        nomes_ccs = [
            row[0]
            for row in db.query(CentroCusto.nome).filter(CentroCusto.id.in_(cc_ids_unicos)).all()
        ]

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
            f'Convite gerado e enviado para {email_destino}!'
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
            'colaborador': colab.nome
        }), 201

    _expirar_convites_vencidos(db)
    db.commit()

    convites = (
        db.query(ConviteAcesso)
        .options(
            joinedload(ConviteAcesso.colaborador).load_only(Colaborador.cracha, Colaborador.nome),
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
            'status': c.status,
            'criado_em': (c.criado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M'),
            'expira_em': (c.expira_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M'),
            'centros_custo': [cc.centro_custo.nome for cc in c.centros_custo]
        }
        for c in convites
    ]

    return jsonify({'sucesso': True, 'convites': lista}), 200


@api_bp.route('/convites/<int:convite_id>/reenviar', methods=['POST'])
def reenviar_convite_api(convite_id):
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def remover_convite_api(convite_id):
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def listar_gestores():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

    db = get_db()
    usuarios = (
        db.query(Usuario)
        .options(
            joinedload(Usuario.colaborador).load_only(Colaborador.cracha, Colaborador.nome),
            selectinload(Usuario.centros_custo)
            .joinedload(UsuarioCentroCusto.centro_custo)
            .load_only(CentroCusto.id, CentroCusto.codigo_cc, CentroCusto.nome)
        )
        .order_by(Usuario.role.desc(), Usuario.id.asc())
        .all()
    )

    return jsonify({
        'sucesso': True,
        'usuario_logado_id': session.get('usuario_id'),
        'gestores': [
            {
                'id': u.id,
                'cracha': u.colaborador.cracha,
                'nome': u.colaborador.nome,
                'role': (u.role or 'GESTOR').upper(),
                'ativo': u.ativo,
                'centros_custo': [f"{uc.centro_custo.codigo_cc} - {uc.centro_custo.nome}" for uc in u.centros_custo],
                'centros_custo_ids': [uc.centro_custo_id for uc in u.centros_custo]
            } for u in usuarios
        ]
    }), 200


@api_bp.route('/gestores/<int:usuario_id>/centros-custo', methods=['PUT'])
def atualizar_ccs_gestor(usuario_id):
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

    data = request.json or {}
    novos_ids = {int(cc_id) for cc_id in data.get('centros_custo_ids', [])}

    db = get_db()
    user = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not user:
        return jsonify({'sucesso': False, 'mensagem': 'Usuário não encontrado.'}), 404

    if (user.role or '').upper() == 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Usuários ROOT não possuem vínculo com Centros de Custo.'}), 400

    if not novos_ids:
        return jsonify({'sucesso': False, 'mensagem': 'Selecione ao menos 1 Centro de Custo para o Gestor.'}), 400

    db.query(UsuarioCentroCusto).filter(UsuarioCentroCusto.usuario_id == usuario_id).delete(synchronize_session=False)
    db.bulk_save_objects([
        UsuarioCentroCusto(usuario_id=usuario_id, centro_custo_id=cc_id)
        for cc_id in novos_ids
    ])

    db.commit()
    return jsonify({'sucesso': True, 'mensagem': 'Centros de Custo atualizados com sucesso!'}), 200


@api_bp.route('/gestores/<int:usuario_id>/privilegios', methods=['PUT'])
def atualizar_privilegios_gestor(usuario_id):
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

    data = request.json or {}
    novo_role = str(data.get('role', '')).strip().upper()
    if novo_role not in ('ROOT', 'GESTOR'):
        return jsonify({'sucesso': False, 'mensagem': 'Perfil inválido. Escolha GESTOR ou ROOT.'}), 400

    if usuario_id == session.get('usuario_id') and novo_role != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Você não pode remover seu próprio privilégio ROOT.'}), 400

    db = get_db()
    user = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not user:
        return jsonify({'sucesso': False, 'mensagem': 'Usuário não encontrado.'}), 404

    if user.role == 'ROOT' and novo_role == 'GESTOR':
        total_roots = (
            db.query(func.count(Usuario.id))
            .filter(Usuario.role == 'ROOT', Usuario.ativo.is_(True))
            .scalar() or 0
        )
        if total_roots <= 1:
            return jsonify({'sucesso': False, 'mensagem': 'O sistema deve manter ao menos 1 administrador ROOT ativo.'}), 400

    user.role = novo_role

    if novo_role == 'ROOT':
        db.query(UsuarioCentroCusto).filter(UsuarioCentroCusto.usuario_id == usuario_id).delete(synchronize_session=False)

    db.commit()
    return jsonify({
        'sucesso': True,
        'mensagem': f'Privilégio atualizado para {novo_role} com sucesso!'
    }), 200


@api_bp.route('/gestores/<int:usuario_id>/senha', methods=['PUT'])
def atualizar_senha_gestor(usuario_id):
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def alternar_status_gestor(usuario_id):
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def executar_etl():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def listar_agendamentos_etl():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

    return jsonify({
        'sucesso': True,
        'agendamentos': obter_status_agendadores()
    }), 200


@api_bp.route('/etl/agendamentos/<string:task_name>', methods=['POST', 'DELETE'])
def configurar_agendamento_etl(task_name):
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def terminal_logs_etl():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

    if request.method == 'DELETE':
        limpar_logs_terminal()
        return jsonify({'sucesso': True}), 200

    after_id = request.args.get('after_id', 0, type=int)
    dados = obter_logs_terminal(after_id=after_id)
    return jsonify({'sucesso': True, **dados}), 200


@api_bp.route('/etl/sql/schema', methods=['GET'])
def obter_schema_sql_autocomplete():
    """Retorna tabelas e colunas do PostgreSQL (public) para o IntelliSense do Console SQL."""
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def executar_sql_console():
    """Executa exclusivamente consultas de leitura (SELECT / WITH) no PostgreSQL da aplicação."""
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def dashboard_metricas():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
        for s in db.query(SolicitacaoHoraExtra).filter(SolicitacaoHoraExtra.status == 'PENDENTE').all()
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
def obter_url_powerbi():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
        qtd_aux_6h_manha = max(0, int(data.get('qtd_aux_6h_manha') or 0))
        qtd_aux_6h_tarde = max(0, int(data.get('qtd_aux_6h_tarde') or 0))
        qtd_prog = int(data.get('qtd_colaboradores_programados') or (qtd_aux_12h + qtd_aux_6h_manha + qtd_aux_6h_tarde))
        leitos_fisicos = int(data.get('leitos_fisicos') or 0)
        leitos_bloqueados = int(data.get('leitos_bloqueados') or 0)
    except (TypeError, ValueError):
        return jsonify({'sucesso': False, 'mensagem': 'Valores numéricos inválidos.'}), 400

    if qtd_prog < 1 or leitos_fisicos < 1:
        return jsonify({'sucesso': False, 'mensagem': 'Informe a equipe de Aux/Tec Enfermagem e os leitos disponíveis.'}), 400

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

    censo = db.query(CensoInternacaoUnidade).filter(CensoInternacaoUnidade.nome_unidade == nome_unidade).first()
    pacientes_internados = censo.qtd_internacao if censo else 0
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


def _normalizar_itens_solicitacao_he(sol: SolicitacaoHoraExtra) -> list[dict]:
    """Garante que cada item de Hora Extra tenha status individual (PENDENTE, APROVADA ou RECUSADA)."""
    justs = []
    if sol.justificativas_json:
        try:
            justs = json.loads(sol.justificativas_json)
        except Exception:
            justs = []

    if not justs:
        qtd = max(1, int(sol.qtd_horas_extras or 1))
        justs = [{'numero': f"{i:02d}", 'justificativa': 'Solicitação de cobertura'} for i in range(1, qtd + 1)]

    status_pai = (sol.status or 'PENDENTE').upper()
    itens_norm = []
    for idx, it in enumerate(justs, start=1):
        st_item = str(it.get('status') or '').strip().upper()
        if st_item not in ('PENDENTE', 'APROVADA', 'RECUSADA'):
            st_item = status_pai if status_pai in ('APROVADA', 'RECUSADA') else 'PENDENTE'
        itens_norm.append({
            'numero': str(it.get('numero') or f"{idx:02d}"),
            'justificativa': str(it.get('justificativa') or '').strip(),
            'status': st_item,
            'motivo_resposta': str(it.get('motivo_resposta') or '').strip(),
            'respondido_por': it.get('respondido_por'),
            'respondido_em': it.get('respondido_em'),
        })
    return itens_norm


@api_bp.route('/programacao-assistencial/historico', methods=['GET'])
def historico_programacao_assistencial():
    id_user = session.get('usuario_id')
    perfil = session.get('usuario_perfil')
    if not id_user:
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    q = (
        db.query(ProgramacaoAssistencial)
        .options(
            joinedload(ProgramacaoAssistencial.gestor).joinedload(Usuario.colaborador),
            selectinload(ProgramacaoAssistencial.remanejamentos),
        )
    )

    if perfil != 'ROOT':
        q = q.filter(ProgramacaoAssistencial.gestor_id == id_user)

    rows = (
        q.order_by(
            ProgramacaoAssistencial.atualizado_em.desc(),
            ProgramacaoAssistencial.data_programacao.desc(),
            ProgramacaoAssistencial.id.desc(),
        )
        .limit(80)
        .all()
    )

    prog_ids = [p.id for p in rows]
    sols_map = {}
    if prog_ids:
        sols_rows = (
            db.query(SolicitacaoHoraExtra)
            .options(joinedload(SolicitacaoHoraExtra.respondido_por).joinedload(Usuario.colaborador))
            .filter(SolicitacaoHoraExtra.programacao_id.in_(prog_ids))
            .all()
        )
        for s in sols_rows:
            justs = _normalizar_itens_solicitacao_he(s)
            resp_nome = (
                s.respondido_por.colaborador.nome
                if s.respondido_por and s.respondido_por.colaborador else None
            )
            sols_map[s.programacao_id] = {
                'id': s.id,
                'grupo_aprovador': s.grupo_aprovador,
                'aprovador_nome': s.aprovador_nome,
                'qtd_horas_extras': len(justs),
                'qtd_pendentes_item': sum(1 for j in justs if j['status'] == 'PENDENTE'),
                'qtd_aprovadas_item': sum(1 for j in justs if j['status'] == 'APROVADA'),
                'qtd_recusadas_item': sum(1 for j in justs if j['status'] == 'RECUSADA'),
                'justificativas': justs,
                'status': s.status,
                'motivo_resposta': s.motivo_resposta or '',
                'respondido_por': resp_nome,
                'respondido_em': (s.respondido_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if s.respondido_em else None,
            }

    condutas_hist_map = {}
    if rows:
        try:
            cond_rows = (
                db.query(OcorrenciaCondutaAssistencial)
                .options(joinedload(OcorrenciaCondutaAssistencial.registrado_por).joinedload(Usuario.colaborador))
                .filter(
                    OcorrenciaCondutaAssistencial.nome_unidade.in_({p.nome_unidade for p in rows}),
                    OcorrenciaCondutaAssistencial.data_programacao.in_({p.data_programacao for p in rows}),
                )
                .all()
            )
            for c in cond_rows:
                condutas_hist_map[(c.nome_unidade, c.data_programacao, (c.turno or '').upper())] = _serializar_conduta_assistencial(c)
        except Exception:
            db.rollback()

    relatorios = []
    for p in rows:
        detalhes_novos = []
        if p.detalhe_colaboradores_novos:
            try:
                detalhes_novos = json.loads(p.detalhe_colaboradores_novos)
            except Exception:
                detalhes_novos = []

        turno_norm = (p.turno or 'DIURNO').strip().upper()
        relatorios.append({
            'id': p.id,
            'nome_unidade': p.nome_unidade,
            'data_iso': p.data_programacao.isoformat(),
            'data_br': p.data_programacao.strftime('%d/%m/%Y'),
            'turno': turno_norm,
            'qtd_programados': p.qtd_colaboradores_programados,
            'qtd_aux_12h': p.qtd_aux_12h or p.qtd_colaboradores_programados,
            'qtd_aux_6h_manha': p.qtd_aux_6h_manha or 0,
            'qtd_aux_6h_tarde': p.qtd_aux_6h_tarde or 0,
            'tem_colaboradores_novos': bool(p.tem_colaboradores_novos),
            'qtd_colaboradores_novos': p.qtd_colaboradores_novos or 0,
            'pacientes_colaboradores_novos': p.pacientes_colaboradores_novos or 0,
            'detalhe_colaboradores_novos': detalhes_novos,
            'qtd_emprestados': p.qtd_emprestados,
            'qtd_recebidos': p.qtd_recebidos,
            'qtd_efetivos': p.qtd_colaboradores_efetivos,
            'leitos_fisicos': p.leitos_fisicos,
            'leitos_bloqueados': p.leitos_bloqueados,
            'leitos_operacionais': p.leitos_operacionais,
            'pacientes_internados': p.pacientes_internados,
            'leitos_vagos': p.leitos_vagos,
            'taxa_ocupacao': float(p.taxa_ocupacao or 0),
            'pacientes_por_colaborador': float(p.pacientes_por_colaborador or 0),
            'leitos_por_colaborador': float(p.leitos_por_colaborador or 0),
            'observacao': p.observacao or '',
            'gestor_nome': p.gestor.colaborador.nome if p.gestor and p.gestor.colaborador else '--',
            'atualizado_em': (p.atualizado_em - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M') if p.atualizado_em else '--',
            'remanejamentos': [
                {
                    'tipo': r.tipo,
                    'quantidade': r.quantidade,
                    'unidade_contraparte': r.unidade_contraparte,
                    'justificativa': r.justificativa or '',
                    'origem_integrada': bool(r.origem_programacao_id),
                }
                for r in p.remanejamentos
            ],
            'solicitacao_hora_extra': sols_map.get(p.id),
            'conduta_assistencial': condutas_hist_map.get((p.nome_unidade, p.data_programacao, turno_norm)),
        })

    return jsonify({'sucesso': True, 'relatorios': relatorios}), 200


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


def _montar_payload_mapa_assistencial(db, data_str: str, turno_raw: str) -> dict:
    """
    Consolida o Censo em tempo real (CENSO_FUNFARME.XLSX) com os resumos enviados
    na Programação Assistencial por Data e Turno.
    """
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
def root_mapa_assistencial():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

    data_str = str(request.args.get('data') or '').strip()
    turno_raw = str(request.args.get('turno') or 'DIURNO').strip().upper()
    db = get_db()
    return jsonify(_montar_payload_mapa_assistencial(db, data_str, turno_raw)), 200


@api_bp.route('/gestor/mapa-integrado', methods=['GET'])
def gestor_mapa_integrado():
    """Rota exclusiva do módulo INTEGRADO para o perfil GESTOR visualizar o Mapa Assistencial."""
    if not session.get('usuario_id'):
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    if session.get('usuario_perfil') not in ('GESTOR', 'ROOT'):
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def listar_coordenadores_root():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def criar_coordenador_root():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def gerenciar_coordenador_item_root(coord_id):
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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


@api_bp.route('/root/configuracao-global/leitos', methods=['GET'])
def listar_leitos_fisicos_root():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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


@api_bp.route('/root/configuracao-global/leitos/upload', methods=['POST'])
def upload_planilha_leitos_root():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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


@api_bp.route('/root/configuracao-global/mapeamento-cc', methods=['GET'])
def listar_mapeamento_cc_mapa():
    """Retorna todas as unidades agrupadas por Complexo e Andar com o status da chavinha do Mapa Assistencial."""
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def atualizar_mapeamento_cc_mapa():
    """Atualiza o status (ligado/desligado) de uma ou várias unidades no Mapa Assistencial."""
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def listar_condutas_catalogo_root():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def criar_conduta_catalogo_root():
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def gerenciar_conduta_catalogo_item_root(conduta_id):
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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


@api_bp.route('/root/mapa-assistencial/ocorrencia-conduta', methods=['POST'])
def salvar_ocorrencia_conduta_mapa():
    """Salva ou atualiza o Registro de Ocorrência e Conduta Aplicada pelo ROOT via UPSERT direto no PostgreSQL."""
    id_user = session.get('usuario_id')
    if not id_user or session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

    data = request.json or {}
    nome_unidade = str(data.get('nome_unidade') or '').strip()
    data_str = str(data.get('data_programacao') or '').strip()
    turno = str(data.get('turno') or '').strip().upper()

    ocorr_ausencia = bool(data.get('ocorrencia_ausencia'))
    ocorr_canc_emp = bool(data.get('ocorrencia_cancelamento_emprestimo'))
    conduta_tipo = str(data.get('conduta_tipo') or '').strip().upper()
    setores_origem = data.get('setores_origem') or []
    outros_texto = str(data.get('outros_texto') or '').strip()

    if not nome_unidade or not data_str or turno not in ('DIURNO', 'NOTURNO'):
        return jsonify({'sucesso': False, 'mensagem': 'Unidade, data e turno são obrigatórios.'}), 400

    if not ocorr_ausencia and not ocorr_canc_emp:
        return jsonify({'sucesso': False, 'mensagem': 'Marque pelo menos uma ocorrência.'}), 400

    db = get_db()
    try:
        _garantir_tabela_ocorrencia_conduta(db)
        catalogo_map = {c.codigo: c for c in _garantir_e_listar_condutas_ativas(db)}
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro no banco: {str(e)}'}), 500

    conduta_obj = catalogo_map.get(conduta_tipo)
    if not conduta_obj:
        return jsonify({'sucesso': False, 'mensagem': 'Selecione uma conduta válida.'}), 400

    try:
        data_prog = datetime.strptime(data_str, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'sucesso': False, 'mensagem': 'Data inválida.'}), 400

    conduta_label = conduta_obj.nome
    conduta_detalhe = None

    if conduta_obj.tipo_complemento == 'SETORES_ORIGEM':
        setores_limpos = [str(s).strip() for s in setores_origem if str(s).strip()]
        if not setores_limpos:
            return jsonify({'sucesso': False, 'mensagem': 'Selecione pelo menos um setor de origem.'}), 400
        conduta_detalhe = f"Origem: {', '.join(setores_limpos)}"
    elif conduta_obj.tipo_complemento == 'TEXTO_LIVRE':
        if len(outros_texto) < 3:
            return jsonify({'sucesso': False, 'mensagem': 'Descreva a conduta aplicada.'}), 400
        conduta_detalhe = outros_texto

    try:
        agora_utc = datetime.now(timezone.utc)
        db.execute(text("""
            INSERT INTO ocorrencias_condutas_assistenciais (
                nome_unidade, data_programacao, turno,
                ocorrencia_ausencia, ocorrencia_cancelamento_emprestimo,
                conduta_tipo, conduta_label, conduta_detalhe,
                registrado_por_id, criado_em, atualizado_em
            ) VALUES (
                :nome_unidade, :data_programacao, :turno,
                :ocorr_ausencia, :ocorr_canc_emp,
                :conduta_tipo, :conduta_label, :conduta_detalhe,
                :registrado_por_id, :agora, :agora
            )
            ON CONFLICT (nome_unidade, data_programacao, turno)
            DO UPDATE SET
                ocorrencia_ausencia = EXCLUDED.ocorrencia_ausencia,
                ocorrencia_cancelamento_emprestimo = EXCLUDED.ocorrencia_cancelamento_emprestimo,
                conduta_tipo = EXCLUDED.conduta_tipo,
                conduta_label = EXCLUDED.conduta_label,
                conduta_detalhe = EXCLUDED.conduta_detalhe,
                registrado_por_id = EXCLUDED.registrado_por_id,
                atualizado_em = EXCLUDED.atualizado_em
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
        dt_fmt = (agora_utc - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M')

        return jsonify({
            'sucesso': True,
            'mensagem': 'Registro de ocorrência e conduta salvo com sucesso!',
            'conduta_assistencial': {
                'ocorrencia_ausencia': ocorr_ausencia,
                'ocorrencia_cancelamento_emprestimo': ocorr_canc_emp,
                'ocorrencias_lista': ocorrencias_lista,
                'conduta_tipo': conduta_obj.codigo,
                'conduta_label': conduta_label,
                'conduta_detalhe': conduta_detalhe or '',
                'resumo_completo': resumo_texto,
                'registrado_por': session.get('usuario_nome', 'Administrador'),
                'atualizado_em': dt_fmt,
            },
        }), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao salvar conduta: {str(e)}'}), 500


AGRUPAMENTOS_SEED_INICIAL = [
    # UTI
    ('UTI', 'UTI', 'HB-7º UTI GERAL I', 1),
    ('UTI', 'UTI', 'HB-7º UTI GERAL II', 2),
    ('UTI', 'UTI', 'HB-7º UTI NEURO BL B', 3),
    ('UTI', 'UTI', 'HB-7º UTI CONV BL C', 4),
    ('UTI', 'UTI', 'HB-5º ANDAR BLA UTI GERAL IV', 5),
    ('UTI', 'UTI', 'HB-4º UNIDADE INTENSIVA', 6),
    ('UTI', 'UTI', 'HB-7º CARDIOINTENSIVISMO', 7),
    ('UTI', 'UTI', 'HB-1º UTI CIRURGICA BLOCO D', 8),
    # Enfermaria SUS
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
    # Enfermaria COV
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
def salvar_agrupamentos_kanban_root():
    """Persiste o estado completo das colunas do Kanban (arrastar e soltar unidades entre grupos)."""
    if session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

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
def listar_solicitacoes_hora_extra_root():
    id_user = session.get('usuario_id')
    if not id_user or session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

    db = get_db()
    status_filtro = str(request.args.get('status') or 'PENDENTE').strip().upper()
    apenas_minhas = str(request.args.get('minhas') or '0').strip() == '1'

    SolicitanteUser = aliased(Usuario)
    SolicitanteColab = aliased(Colaborador)
    RespUser = aliased(Usuario)
    RespColab = aliased(Colaborador)

    q = (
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
    )

    if apenas_minhas:
        q = q.filter(SolicitacaoHoraExtra.aprovador_usuario_id == int(id_user))

    rows = q.order_by(SolicitacaoHoraExtra.criado_em.desc()).limit(200).all()

    todas_sols = db.query(SolicitacaoHoraExtra).all()
    horas_pendentes = 0
    horas_aprovadas = 0
    horas_recusadas = 0
    horas_minhas_pendentes = 0

    for s_all in todas_sols:
        itens_all = _normalizar_itens_solicitacao_he(s_all)
        eh_minha = bool(s_all.aprovador_usuario_id and int(s_all.aprovador_usuario_id) == int(id_user))
        for it in itens_all:
            if it['status'] == 'APROVADA':
                horas_aprovadas += 1
            elif it['status'] == 'RECUSADA':
                horas_recusadas += 1
            else:
                horas_pendentes += 1
                if eh_minha:
                    horas_minhas_pendentes += 1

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
            'direcionada_a_mim': bool(sol.aprovador_usuario_id and int(sol.aprovador_usuario_id) == int(id_user)),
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
            'minhas_pendentes': horas_minhas_pendentes,
        }
    }), 200



@api_bp.route('/root/solicitacoes-hora-extra/<int:sol_id>/responder', methods=['PUT'])
def responder_solicitacao_hora_extra_root(sol_id):
    id_user = session.get('usuario_id')
    if not id_user or session.get('usuario_perfil') != 'ROOT':
        return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 403

    data = request.json or {}
    decisao = str(data.get('decisao') or '').strip().upper()
    motivo = str(data.get('motivo') or '').strip() or None
    item_numero_raw = data.get('item_numero')
    item_numero = str(item_numero_raw).strip() if item_numero_raw not in (None, '') else None

    if decisao not in ('APROVADA', 'RECUSADA'):
        return jsonify({'sucesso': False, 'mensagem': 'Decisão inválida. Escolha APROVADA ou RECUSADA.'}), 400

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

        agora_utc = datetime.now(timezone.utc)
        dt_br_fmt = (agora_utc - timedelta(hours=3)).strftime('%d/%m/%Y %H:%M')
        autor_nome = session.get('usuario_nome') or 'Administrador'

        itens = _normalizar_itens_solicitacao_he(sol)
        encontrou_alvo = False

        for it in itens:
            num_item = str(it['numero']).strip()
            if item_numero is not None:
                if num_item == item_numero or num_item.zfill(2) == item_numero.zfill(2):
                    it['status'] = decisao
                    it['motivo_resposta'] = motivo or ''
                    it['respondido_por'] = autor_nome
                    it['respondido_em'] = dt_br_fmt
                    encontrou_alvo = True
            else:
                if it['status'] == 'PENDENTE':
                    it['status'] = decisao
                    it['motivo_resposta'] = motivo or ''
                    it['respondido_por'] = autor_nome
                    it['respondido_em'] = dt_br_fmt
                    encontrou_alvo = True

        if item_numero is not None and not encontrou_alvo:
            db.rollback()
            return jsonify({'sucesso': False, 'mensagem': f'Solicitação HE {item_numero} não encontrada.'}), 404

        sol.justificativas_json = json.dumps(itens, ensure_ascii=False)

        if any(it['status'] == 'PENDENTE' for it in itens):
            sol.status = 'PENDENTE'
        elif all(it['status'] == 'RECUSADA' for it in itens):
            sol.status = 'RECUSADA'
        else:
            sol.status = 'APROVADA'

        sol.motivo_resposta = motivo
        sol.respondido_por_id = int(id_user)
        sol.respondido_em = agora_utc
        sol.atualizado_em = agora_utc

        db.commit()
        alvo_txt = f"Solicitação HE {item_numero.zfill(2)}" if item_numero is not None else "Todas as solicitações pendentes"
        return jsonify({
            'sucesso': True,
            'mensagem': f'{alvo_txt} ({sol.nome_unidade}) marcada como {decisao}!'
        }), 200
    except Exception as e:
        db.rollback()
        return jsonify({'sucesso': False, 'mensagem': f'Erro ao responder solicitação: {str(e)}'}), 500


@api_bp.route('/aprovadores-hora-extra', methods=['GET'])
def listar_aprovadores_hora_extra():
    if not session.get('usuario_id'):
        return jsonify({'sucesso': False, 'mensagem': 'Não autenticado.'}), 401

    db = get_db()
    rows = (
        db.query(
            Usuario.id,
            Usuario.role,
            Colaborador.cracha,
            Colaborador.nome,
        )
        .join(Colaborador, Usuario.colaborador_id == Colaborador.id)
        .filter(
            Usuario.ativo.is_(True),
            Colaborador.ativo.is_(True),
            Usuario.role == 'ROOT',
        )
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
                'label': f"{r.cracha} — {r.nome}",
            }
            for r in rows
        ],
    }), 200
```

### Arquivo: `app/models/__init__.py`
```python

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
    status = Column(String(20), default="DISPONIVEL", nullable=False)
    expira_em = Column(DateTime(timezone=True), nullable=False)
    criado_por_id = Column(Integer, ForeignKey("usuarios.id", ondelete="RESTRICT"), nullable=False)
    criado_em = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    utilizado_em = Column(DateTime(timezone=True), nullable=True)

    colaborador = relationship("Colaborador")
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
        UniqueConstraint(
            "nome_unidade", "data_programacao", "turno",
            name="uq_ocorr_conduta_unidade_data_turno",
        ),
        CheckConstraint("turno IN ('DIURNO', 'NOTURNO')", name="ck_ocorr_conduta_turno"),
        Index("ix_ocorr_conduta_data_turno", "data_programacao", "turno"),
    )

    id = Column(Integer, primary_key=True)
    nome_unidade = Column(String(180), nullable=False, index=True)
    data_programacao = Column(Date, nullable=False, index=True)
    turno = Column(String(15), nullable=False)

    ocorrencia_ausencia = Column(Boolean, default=False, nullable=False)
    ocorrencia_cancelamento_emprestimo = Column(Boolean, default=False, nullable=False)

    conduta_tipo = Column(String(50), nullable=False)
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
```

### Arquivo: `app/services/__init__.py`
```python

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
from datetime import datetime, timezone
import pandas as pd
import requests
from dotenv import load_dotenv
from sqlalchemy import create_engine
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
    e conta exatamente quantas linhas existem por unidade.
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
            str(v).replace("\xa0", " ").strip().lower()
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

    col_unidade = next((c for c in df.columns if "unidade de intern" in c.lower() or c.lower() == "unidade"), None)
    if not col_unidade:
        raise ValueError(f"Coluna 'Unidade de internação' não identificada em '{nome_arquivo}'.")

    serie_unidades = (
        df[col_unidade]
        .dropna()
        .astype(str)
        .str.replace("\xa0", " ", regex=False)
        .str.strip()
    )
    serie_unidades = serie_unidades[
        (serie_unidades != "")
        & (serie_unidades.str.lower() != "unidade de internação")
        & (~serie_unidades.str.lower().str.startswith("total"))
    ]

    contagem = serie_unidades.value_counts().sort_index()
    registros = [
        {"nome_unidade": str(unidade), "qtd_internacao": int(qtd)}
        for unidade, qtd in contagem.items()
    ]
    return nome_arquivo, registros


def persistir_censo_no_banco(db, itens: list[dict]) -> dict:
    """Garante a existência da tabela e grava nome_unidade + qtd_internacao no PostgreSQL."""
    from app.models.models import Base, CensoInternacaoUnidade

    # Garante que censo_internacao_unidades (e programacoes_assistenciais) existam no banco
    bind_engine = db.get_bind()
    if bind_engine is not None:
        Base.metadata.create_all(bind=bind_engine)

    agora_utc = datetime.now(timezone.utc)
    mapa_unidades = {}
    for item in itens:
        nome = str(item.get("nome_unidade") or "").replace("\xa0", " ").strip()
        qtd = int(item.get("qtd_internacao") or 0)
        if nome:
            mapa_unidades[nome] = mapa_unidades.get(nome, 0) + qtd

    nomes_atuais = set(mapa_unidades.keys())

    if nomes_atuais:
        db.query(CensoInternacaoUnidade).filter(
            CensoInternacaoUnidade.nome_unidade.notin_(list(nomes_atuais))
        ).update(
            {"qtd_internacao": 0, "atualizado_em": agora_utc},
            synchronize_session=False,
        )

    if mapa_unidades:
        valores_upsert = [
            {
                "nome_unidade": nome,
                "qtd_internacao": qtd,
                "atualizado_em": agora_utc,
            }
            for nome, qtd in mapa_unidades.items()
        ]
        stmt = pg_insert(CensoInternacaoUnidade.__table__).values(valores_upsert)
        stmt = stmt.on_conflict_do_update(
            index_elements=["nome_unidade"],
            set_={
                "qtd_internacao": stmt.excluded.qtd_internacao,
                "atualizado_em": stmt.excluded.atualizado_em,
            },
        )
        db.execute(stmt)

    db.commit()
    return {
        "sucesso": True,
        "unidades_atualizadas": len(mapa_unidades),
        "total_internados": sum(mapa_unidades.values()),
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

```

### Arquivo: `app/views/css/analise_he.css`
```css
:root {
    --bg-body: #f1f5f9;
    --bg-surface: #ffffff;
    --bg-subtle: #f8fafc;
    --border-color: #e2e8f0;
    --funfarme-blue: #1e3a8a;
    --funfarme-blue-dark: #172554;
    --funfarme-blue-mid: #1d4ed8;
    --primary-accent: #0284c7;
    --success: #059669;
    --success-bright: #10b981;
    --warning: #d97706;
    --danger: #dc2626;
    --text-main: #0f172a;
    --text-secondary: #334155;
    --text-muted: #64748b;
    --sidebar-width: 268px;
}

* { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }

body {
    background-color: var(--bg-body);
    background-image:
        radial-gradient(circle at 8% 12%, rgba(30, 58, 138, 0.06), transparent 36%),
        radial-gradient(circle at 92% 88%, rgba(2, 132, 199, 0.06), transparent 40%);
    color: var(--text-main);
    min-height: 100vh;
    display: flex;
}

.is-hidden { display: none !important; }

/* SIDEBAR */
.sidebar {
    width: var(--sidebar-width);
    min-height: 100vh;
    position: fixed;
    top: 0;
    left: 0;
    z-index: 60;
    background: linear-gradient(175deg, #1e3a8a 0%, #172554 100%);
    border-right: 1px solid rgba(255, 255, 255, 0.14);
    box-shadow: 6px 0 28px rgba(15, 23, 42, 0.18);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 22px 16px;
    transition: transform 0.25s ease;
}

.sidebar-top { display: flex; flex-direction: column; gap: 22px; }

.brand-box {
    display: flex;
    flex-direction: column;
    gap: 10px;
    padding: 4px 8px 16px 8px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.14);
}
.brand-box img { height: 60px; width: fit-content; object-fit: contain; filter: brightness(0) invert(1); }
.brand-title { font-size: 1rem; font-weight: 800; color: #ffffff; letter-spacing: -0.2px; }

.nav-section-label {
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.9px;
    color: #93c5fd;
    padding: 0 10px;
    margin-bottom: 8px;
}

.glass-menu { display: flex; flex-direction: column; gap: 8px; }

.glass-nav-btn {
    width: 100%;
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 11px 13px;
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.12);
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    color: #e2e8f0;
    font-size: 0.86rem;
    font-weight: 600;
    text-align: left;
    cursor: pointer;
    transition: all 0.2s ease;
    position: relative;
    overflow: hidden;
}

.glass-nav-btn:hover {
    background: rgba(255, 255, 255, 0.16);
    border-color: rgba(255, 255, 255, 0.30);
    color: #ffffff;
    transform: translateX(3px);
}

.glass-nav-btn.active {
    background: rgba(255, 255, 255, 0.96);
    border-color: #ffffff;
    color: var(--funfarme-blue);
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.22);
}

.glass-nav-btn.active::before {
    content: "";
    position: absolute;
    left: 0;
    top: 20%;
    height: 60%;
    width: 4px;
    border-radius: 0 4px 4px 0;
    background: #38bdf8;
}

.nav-icon-wrap {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(255, 255, 255, 0.12);
    border: 1px solid rgba(255, 255, 255, 0.14);
    color: #dbeafe;
    flex-shrink: 0;
    transition: all 0.2s ease;
}

.glass-nav-btn:hover .nav-icon-wrap { background: rgba(255, 255, 255, 0.22); color: #ffffff; }
.glass-nav-btn.active .nav-icon-wrap { background: var(--funfarme-blue); border-color: var(--funfarme-blue); color: #ffffff; }

.sidebar-footer {
    padding-top: 14px;
    border-top: 1px solid rgba(255, 255, 255, 0.14);
    display: flex;
    flex-direction: column;
    gap: 10px;
}

.user-glass-card {
    background: rgba(255, 255, 255, 0.10);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 12px;
    padding: 12px;
    display: flex;
    flex-direction: column;
    gap: 6px;
}
.user-name { font-size: 0.84rem; font-weight: 700; color: #ffffff; }
.user-meta { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
.user-cracha { font-size: 0.74rem; color: #bfdbfe; font-weight: 500; }

.badge-role {
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 0.66rem;
    font-weight: 700;
    letter-spacing: 0.4px;
    text-transform: uppercase;
}
.badge-root { background: rgba(56, 189, 248, 0.22); color: #bae6fd; border: 1px solid rgba(125, 211, 252, 0.45); }
.badge-gestor { background: rgba(16, 185, 129, 0.25); color: #a7f3d0; border: 1px solid rgba(110, 231, 183, 0.45); }

.btn-logout {
    width: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    background: rgba(239, 68, 68, 0.18);
    color: #fecaca;
    border: 1px solid rgba(252, 165, 165, 0.35);
    padding: 9px 14px;
    border-radius: 10px;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    text-decoration: none;
    transition: 0.2s;
}
.btn-logout:hover { background: #dc2626; color: #ffffff; border-color: #dc2626; }

/* ÁREA PRINCIPAL */
.main-wrapper { margin-left: var(--sidebar-width); flex: 1; min-width: 0; display: flex; flex-direction: column; }

.mobile-topbar {
    display: none;
    background: var(--funfarme-blue);
    color: #ffffff;
    padding: 12px 18px;
    align-items: center;
    justify-content: space-between;
    position: sticky;
    top: 0;
    z-index: 45;
}
.btn-menu-mobile {
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.25);
    color: #ffffff;
    padding: 7px 10px;
    border-radius: 8px;
    cursor: pointer;
    display: flex;
    align-items: center;
}
.sidebar-overlay { display: none; position: fixed; inset: 0; background: rgba(15, 23, 42, 0.45); z-index: 55; }

.container { max-width: 1320px; width: 100%; margin: 26px auto; padding: 0 26px; flex: 1; }

@media (max-width: 920px) {
    .sidebar { transform: translateX(-100%); }
    .sidebar.open { transform: translateX(0); }
    .sidebar-overlay.open { display: block; }
    .main-wrapper { margin-left: 0; }
    .mobile-topbar { display: flex; }
    .container { padding: 0 16px; margin: 18px auto; }
}

/* KPIs CIRCULARES PREMIUM (PALETA FUNFARME) */
.premium-kpi-panel {
    position: relative;
    overflow: hidden;
    background: linear-gradient(135deg, #ffffff 0%, #f8fafc 55%, #eff6ff 100%);
    border: 1px solid var(--border-color);
    border-radius: 22px;
    padding: 22px 28px 20px;
    margin-bottom: 24px;
    box-shadow: 0 12px 28px -16px rgba(15, 23, 42, 0.18);
}
.premium-kpi-panel::before {
    content: "";
    position: absolute;
    top: -40px;
    right: -40px;
    width: 140px;
    height: 140px;
    border-radius: 50%;
    background: rgba(30, 58, 138, 0.06);
    pointer-events: none;
}
.premium-kpi-panel::after {
    content: "";
    position: absolute;
    bottom: -45px;
    left: -30px;
    width: 130px;
    height: 130px;
    border-radius: 50%;
    background: rgba(5, 150, 105, 0.06);
    pointer-events: none;
}
.premium-kpi-header {
    position: relative;
    z-index: 1;
    text-align: center;
    font-size: 0.96rem;
    font-weight: 800;
    color: var(--funfarme-blue);
    margin-bottom: 20px;
    letter-spacing: -0.01em;
}
.premium-kpi-rings {
    position: relative;
    z-index: 1;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 36px;
}
.premium-kpi-ring-card {
    width: 136px;
    height: 136px;
    border-radius: 50%;
    background: linear-gradient(145deg, #ffffff 0%, #f8fafc 100%);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 12px;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.premium-kpi-ring-card:hover {
    transform: translateY(-3px) scale(1.03);
}

/* 1. PENDENTES (ÂMBAR DO PROJETO) */
.ring-pendente {
    border: 4px solid #f59e0b;
    box-shadow:
        0 0 0 5px rgba(245, 158, 11, 0.14),
        0 12px 24px -10px rgba(217, 119, 6, 0.35),
        inset 0 2px 6px rgba(255, 255, 255, 0.95);
}
.ring-pendente .premium-kpi-num { color: var(--warning); }

/* 2. ANALISADAS (VERDE ESMERALDA DO PROJETO) */
.ring-analisada {
    border: 4px solid var(--success-bright);
    box-shadow:
        0 0 0 5px rgba(16, 185, 129, 0.14),
        0 12px 24px -10px rgba(5, 150, 105, 0.35),
        inset 0 2px 6px rgba(255, 255, 255, 0.95);
}
.ring-analisada .premium-kpi-num { color: var(--success); }

/* 3. GESTORES ATIVOS (AZUL FUNFARME DO PROJETO) */
.ring-info {
    border: 4px solid var(--funfarme-blue-mid);
    box-shadow:
        0 0 0 5px rgba(29, 78, 216, 0.14),
        0 12px 24px -10px rgba(30, 58, 138, 0.35),
        inset 0 2px 6px rgba(255, 255, 255, 0.95);
}
.ring-info .premium-kpi-num { color: var(--funfarme-blue); }

/* 4. CONVITES ATIVOS (SLATE / MARINHO DO PROJETO) */
.ring-neutro {
    border: 4px solid var(--text-muted);
    box-shadow:
        0 0 0 5px rgba(100, 116, 139, 0.12),
        0 12px 24px -10px rgba(15, 23, 42, 0.25),
        inset 0 2px 6px rgba(255, 255, 255, 0.95);
}
.ring-neutro .premium-kpi-num { color: var(--text-main); }

.premium-kpi-num {
    font-size: 1.8rem;
    font-weight: 800;
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
}
.premium-kpi-lbl {
    margin-top: 5px;
    font-size: 0.72rem;
    font-weight: 700;
    color: var(--text-muted);
    line-height: 1.2;
}
.premium-kpi-footer-pill {
    position: relative;
    z-index: 1;
    margin: 20px auto 0;
    width: fit-content;
    background: var(--bg-surface);
    border: 1px solid var(--border-color);
    border-radius: 999px;
    padding: 5px 16px;
    font-size: 0.73rem;
    font-weight: 600;
    color: var(--text-secondary);
    box-shadow: 0 4px 12px -6px rgba(15, 23, 42, 0.12);
}

.tab-content { display: none; }
.tab-content.active { display: block; }

/* PAINÉIS E CONTROLES COMPARTILHADOS */
.panel {
    background: var(--bg-surface);
    border: 1px solid var(--border-color);
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 20px;
    box-shadow: 0 4px 20px rgba(15, 23, 42, 0.04);
}
.panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 20px;
}
.panel-title { font-size: 1.1rem; font-weight: 800; color: var(--funfarme-blue); letter-spacing: -0.2px; }

.filters-row { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }
.input-control, .select-control, .textarea-control {
    background: var(--bg-surface);
    border: 1px solid #cbd5e1;
    color: var(--text-main);
    padding: 10px 13px;
    border-radius: 10px;
    font-size: 0.86rem;
    outline: none;
    transition: all 0.2s ease;
}
.textarea-control { width: 100%; min-height: 88px; resize: vertical; line-height: 1.45; }
.input-control:focus, .select-control:focus, .textarea-control:focus {
    border-color: var(--funfarme-blue);
    box-shadow: 0 0 0 3px rgba(30, 58, 138, 0.12);
}

/* BOTÕES */
.btn {
    padding: 10px 18px;
    border-radius: 10px;
    border: none;
    font-size: 0.85rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    letter-spacing: 0.1px;
}
.btn:hover:not(:disabled) { transform: translateY(-1px); }
.btn:active:not(:disabled) { transform: translateY(0); }
.btn-primary { background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%); color: #ffffff; box-shadow: 0 4px 12px rgba(30, 58, 138, 0.24); }
.btn-outline { background: #f8fafc; color: var(--funfarme-blue); border: 1px solid #cbd5e1; }
.btn-outline:hover:not(:disabled) { background: #eff6ff; border-color: var(--funfarme-blue); }
.btn-secondary { background: #e2e8f0; color: var(--text-secondary); }
.btn-secondary:hover:not(:disabled) { background: #cbd5e1; }
.btn-success { background: linear-gradient(135deg, #059669 0%, #10b981 100%); color: #ffffff; }
.btn-warning { background: linear-gradient(135deg, #d97706 0%, #f59e0b 100%); color: #ffffff; }
.btn-danger { background: linear-gradient(135deg, #dc2626 0%, #ef4444 100%); color: #ffffff; }
.btn-sm { padding: 6px 12px; font-size: 0.78rem; border-radius: 8px; gap: 6px; white-space: nowrap; }
.btn:disabled { opacity: 0.6; cursor: not-allowed; }

/* TABELAS & STATUS PILLS COMPARTILHADOS */
.table-wrapper { overflow: visible; }
@media (max-width: 768px) {
    .table-wrapper { overflow-x: auto; }
}
table { width: 100%; border-collapse: collapse; font-size: 0.85rem; }
th, td { padding: 14px 16px; text-align: left; border-bottom: 1px solid var(--border-color); vertical-align: middle; }
th { color: var(--text-muted); font-weight: 700; font-size: 0.74rem; text-transform: uppercase; background: var(--bg-subtle); letter-spacing: 0.3px; }
tr:hover td { background: #f8fafc; }

.status-pill { padding: 4px 11px; border-radius: 999px; font-size: 0.72rem; font-weight: 700; display: inline-block; }
.pill-pendente { background: #fef3c7; color: #b45309; border: 1px solid #fde68a; }
.pill-analisada, .pill-disponivel, .pill-ativo { background: #d1fae5; color: #065f46; border: 1px solid #a7f3d0; }
.pill-utilizado { background: #dbeafe; color: #1e40af; border: 1px solid #bfdbfe; }
.pill-gestor-badge { background: #f1f5f9; color: #334155; border: 1px solid #cbd5e1; }
.pill-inativo, .pill-expirado { background: #fee2e2; color: #b91c1c; border: 1px solid #fecaca; }

.acoes-row { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }

/* FORMULÁRIOS & CHECKLISTS COMPARTILHADOS */
.form-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; }
.field-group { display: flex; flex-direction: column; gap: 6px; }
.field-group label { font-size: 0.8rem; color: var(--text-secondary); font-weight: 700; }

.cc-checklist { max-height: 270px; overflow-y: auto; background: var(--bg-subtle); border: 1px solid #cbd5e1; border-radius: 10px; padding: 12px; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 8px; }
.cc-item { display: flex; align-items: center; gap: 8px; font-size: 0.82rem; color: var(--text-secondary); cursor: pointer; padding: 7px 10px; border-radius: 8px; background: #ffffff; border: 1px solid #e2e8f0; }
.cc-item:hover { border-color: var(--funfarme-blue); background: #eff6ff; }

.step-pane { display: none; }
.step-pane.active { display: block; animation: fadeIn 0.22s ease; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: translateY(0); } }

/* MODAIS GLOBAIS & TOAST */
.modal-backdrop { position: fixed; inset: 0; background: rgba(15, 23, 42, 0.55); backdrop-filter: blur(4px); display: none; align-items: center; justify-content: center; padding: 16px; z-index: 100; }
.modal-backdrop.modal-top { z-index: 150; }
.modal-card { background: #ffffff; border: 1px solid var(--border-color); border-radius: 16px; max-width: 560px; width: 100%; padding: 24px; box-shadow: 0 20px 40px rgba(15, 23, 42, 0.2); max-height: 92vh; display: flex; flex-direction: column; }
.modal-card.modal-lg { max-width: 1060px; }
.modal-card.modal-md { max-width: 760px; }

.modal-header { margin-bottom: 16px; border-bottom: 1px solid var(--border-color); padding-bottom: 12px; display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; }
.modal-header h3 { font-size: 1.1rem; color: var(--funfarme-blue); }
.modal-info { font-size: 0.82rem; color: var(--text-muted); margin-top: 4px; }
.modal-body-scroll { overflow-y: auto; flex: 1; }
.modal-actions { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-top: 18px; padding-top: 14px; border-top: 1px solid var(--border-color); }

.confirm-card { max-width: 410px; text-align: center; padding: 28px 24px; animation: fadeIn 0.18s ease; }
.confirm-icon-danger { width: 52px; height: 52px; border-radius: 14px; background: #fef2f2; border: 1px solid #fecaca; color: #dc2626; display: flex; align-items: center; justify-content: center; margin: 0 auto 14px auto; }
.confirm-title { font-size: 1.08rem; font-weight: 800; color: var(--text-main); margin-bottom: 6px; }
.confirm-desc { font-size: 0.85rem; color: var(--text-muted); line-height: 1.45; margin-bottom: 22px; }
.confirm-actions { display: flex; gap: 10px; justify-content: center; }
.confirm-actions .btn { flex: 1; padding: 10px 14px; }

.toast { position: fixed; bottom: 24px; right: 24px; padding: 12px 18px; border-radius: 10px; font-size: 0.85rem; font-weight: 600; color: #fff; background: var(--funfarme-blue); box-shadow: 0 10px 25px rgba(15, 23, 42, 0.25); display: none; z-index: 250; max-width: 480px; line-height: 1.4; }
```

### Arquivo: `app/views/css/convite.css`
```css
/* STEPPER & CONVITES DE ACESSO */
.stepper-bar { display: flex; align-items: center; justify-content: space-between; background: var(--bg-subtle); border: 1px solid var(--border-color); border-radius: 12px; padding: 14px 20px; margin-bottom: 22px; gap: 8px; }
.step-item { display: flex; align-items: center; gap: 9px; flex: 1; }
.step-circle { width: 30px; height: 30px; border-radius: 50%; background: #e2e8f0; color: var(--text-muted); font-weight: 800; font-size: 0.82rem; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.step-item.active .step-circle { background: var(--funfarme-blue); color: #ffffff; box-shadow: 0 0 0 4px rgba(30, 58, 138, 0.14); }
.step-item.completed .step-circle { background: var(--success); color: #ffffff; }
.step-title { font-size: 0.83rem; font-weight: 700; color: var(--text-muted); white-space: nowrap; }
.step-item.active .step-title { color: var(--funfarme-blue); }
.step-item.completed .step-title { color: var(--success); }
.step-divider { height: 2px; flex: 0.3; background: #cbd5e1; border-radius: 2px; }
@media (max-width: 820px) { .stepper-bar { flex-direction: column; align-items: flex-start; } .step-divider { display: none; } }

.step-actions { display: flex; justify-content: space-between; align-items: center; margin-top: 22px; padding-top: 16px; border-top: 1px solid var(--border-color); gap: 10px; }

.alerta-duplicado-box { margin-top: 14px; padding: 12px 16px; border-radius: 10px; background: #fef2f2; border: 1px solid #fecaca; color: #b91c1c; font-size: 0.84rem; font-weight: 600; display: none; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
.gestor-pill-banner { display: inline-flex; align-items: center; gap: 8px; background: #eff6ff; border: 1px solid #bfdbfe; color: var(--funfarme-blue); padding: 8px 14px; border-radius: 10px; font-size: 0.84rem; font-weight: 700; margin-bottom: 14px; }

.review-card { background: var(--bg-subtle); border: 1px solid var(--border-color); border-radius: 12px; padding: 18px; display: flex; flex-direction: column; gap: 12px; }
.review-row { display: flex; justify-content: space-between; flex-wrap: wrap; gap: 8px; padding-bottom: 10px; border-bottom: 1px dashed #cbd5e1; font-size: 0.86rem; }
.review-row:last-child { border-bottom: none; padding-bottom: 0; }
.review-chips { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 4px; }
.review-chip { background: #dbeafe; color: var(--funfarme-blue); font-size: 0.75rem; font-weight: 700; padding: 3px 10px; border-radius: 999px; }

.step4-status-card { border-radius: 14px; padding: 26px 24px; text-align: center; display: flex; flex-direction: column; align-items: center; gap: 12px; }
.step4-status-card.status-ok { background: #ecfdf5; border: 1.5px solid #6ee7b7; }
.step4-status-card.status-warn { background: #fffbeb; border: 1.5px solid #fcd34d; }
.step4-icon { width: 54px; height: 54px; border-radius: 16px; display: flex; align-items: center; justify-content: center; }
.status-ok .step4-icon { background: #d1fae5; color: #059669; border: 1px solid #a7f3d0; }
.status-warn .step4-icon { background: #fef3c7; color: #d97706; border: 1px solid #fde68a; }
.step4-title { font-size: 1.15rem; font-weight: 800; }
.status-ok .step4-title { color: #065f46; }
.status-warn .step4-title { color: #92400e; }
.step4-desc { font-size: 0.88rem; color: #334155; max-width: 520px; line-height: 1.45; }
.step4-erro-detalhe { background: #fef2f2; border: 1px solid #fecaca; color: #b91c1c; font-size: 0.8rem; padding: 8px 14px; border-radius: 8px; max-width: 560px; word-break: break-word; }
.step4-hash-box { display: inline-flex; align-items: center; gap: 12px; background: #ffffff; border: 1.5px dashed #94a3b8; padding: 10px 18px; border-radius: 12px; margin-top: 6px; }
.codigo-destaque { font-family: monospace; font-size: 1.4rem; font-weight: 800; letter-spacing: 3px; color: var(--funfarme-blue); }
```

### Arquivo: `app/views/css/dashboard_powerbi.css`
```css
.dashboard-pbi-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 22px;
    box-shadow: 0 10px 25px -10px rgba(15, 23, 42, 0.08);
    display: flex;
    flex-direction: column;
    gap: 18px;
}

.dashboard-pbi-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 16px;
    padding-bottom: 16px;
    border-bottom: 1px solid #e2e8f0;
}

.dashboard-pbi-title-group h2 {
    margin: 6px 0 4px 0;
    font-size: 1.25rem;
    font-weight: 700;
    color: #0f172a;
}

.dashboard-pbi-title-group p {
    margin: 0;
    font-size: 0.9rem;
    color: #64748b;
}

.dashboard-pbi-badge {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(37, 99, 235, 0.1);
    color: #1d4ed8;
    border: 1px solid rgba(37, 99, 235, 0.25);
}

.dashboard-pbi-actions {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.btn-pbi-primary {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #1d4ed8;
    color: #ffffff;
    border: none;
    border-radius: 10px;
    padding: 10px 16px;
    font-size: 0.88rem;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.2s ease, transform 0.15s ease;
}

.btn-pbi-primary:hover {
    background: #1e40af;
    transform: translateY(-1px);
}

.btn-pbi-secondary {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #f1f5f9;
    color: #334155;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 0.88rem;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.2s ease;
}

.btn-pbi-secondary:hover {
    background: #e2e8f0;
}

.dashboard-pbi-frame-wrap {
    width: 100%;
    height: calc(100vh - 230px);
    min-height: 540px;
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #cbd5e1;
    background: #f8fafc;
}

.dashboard-pbi-frame-wrap iframe {
    width: 100%;
    height: 100%;
    display: block;
}

@media (max-width: 768px) {
    .dashboard-pbi-frame-wrap {
        height: 480px;
        min-height: 420px;
    }
}
```

### Arquivo: `app/views/css/gestao_perfis.css`
```css
/* DROPDOWN E MODAIS DE GESTÃO DE PERFIS */
.perfil-action-menu { position: relative; display: inline-flex; justify-content: flex-end; }
.btn-gerenciar-perfil {
    background: #ffffff;
    color: var(--funfarme-blue);
    border: 1px solid #cbd5e1;
    padding: 7px 13px;
    border-radius: 9px;
    font-size: 0.8rem;
    font-weight: 700;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    white-space: nowrap;
    transition: all 0.18s ease;
}
.btn-gerenciar-perfil:hover { background: #eff6ff; border-color: var(--funfarme-blue); }

.perfil-dropdown {
    position: fixed;
    min-width: 215px;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 12px;
    box-shadow: 0 16px 36px rgba(15, 23, 42, 0.22);
    padding: 6px;
    z-index: 200;
    display: none;
    flex-direction: column;
    gap: 2px;
    animation: fadeIn 0.14s ease;
}
.perfil-dropdown.open { display: flex; }

.dropdown-item {
    width: 100%;
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 9px 12px;
    border: none;
    background: transparent;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 600;
    color: #0f172a;
    cursor: pointer;
    text-align: left;
    transition: background 0.15s ease, color 0.15s ease;
}
.dropdown-item:hover:not(:disabled) { background: #eff6ff; color: var(--funfarme-blue); }
.dropdown-item:disabled { color: #94a3b8; background: #f8fafc; cursor: not-allowed; }
.dropdown-item.item-danger { color: #dc2626; }
.dropdown-item.item-danger:hover:not(:disabled) { background: #fef2f2; color: #b91c1c; }
.dropdown-item.item-success { color: #059669; }
.dropdown-item.item-success:hover:not(:disabled) { background: #ecfdf5; color: #047857; }
.dropdown-divider { height: 1px; background: #e2e8f0; margin: 4px 6px; }

.role-option-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 14px 0; }
.role-option-card { border: 2px solid #cbd5e1; border-radius: 12px; padding: 16px; cursor: pointer; background: #f8fafc; display: flex; flex-direction: column; gap: 6px; }
.role-option-card:hover { border-color: var(--funfarme-blue); background: #eff6ff; }
.role-option-card.selected { border-color: var(--funfarme-blue); background: #eff6ff; }
.role-option-title { font-size: 0.95rem; font-weight: 800; color: var(--funfarme-blue); display: flex; align-items: center; justify-content: space-between; }
.role-option-desc { font-size: 0.78rem; color: var(--text-muted); line-height: 1.4; }
```

### Arquivo: `app/views/css/integracao_senior.css`
```css
/* INTEGRAÇÃO SENIOR VETORH — LAYOUT MODULAR COM SVG E PROGRESSO */
.etl-panel-full {
    width: 100%;
    max-width: 100%;
}

.etl-topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 14px;
    padding-bottom: 16px;
    margin-bottom: 20px;
    border-bottom: 1px solid var(--border-color);
}

.etl-topbar-left {
    display: flex;
    align-items: center;
    gap: 10px;
}

.etl-recovery-pill {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-size: 0.72rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(16, 185, 129, 0.1);
    color: #047857;
    border: 1px solid rgba(16, 185, 129, 0.28);
}

/* SUB-ABAS LIMPAS SEM OUTLINE PRETO */
.etl-subnav {
    display: inline-flex;
    background: #f1f5f9;
    padding: 4px;
    border-radius: 10px;
    border: 1px solid #e2e8f0;
    gap: 4px;
}

.etl-subtab {
    border: 1px solid transparent;
    outline: none;
    background: transparent;
    color: #475569;
    font-size: 0.82rem;
    font-weight: 600;
    padding: 7px 14px;
    border-radius: 7px;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 7px;
    transition: all 0.18s ease;
}

.etl-subtab:focus,
.etl-subtab:focus-visible {
    outline: none;
}

.etl-subtab:hover {
    color: #0f172a;
    background: rgba(255, 255, 255, 0.55);
}

.etl-subtab.active {
    background: #ffffff;
    color: #0f172a;
    border-color: #e2e8f0;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.06);
}

.subtab-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10b981;
}

.etl-subview {
    display: none;
}

.etl-subview.active {
    display: block;
}

/* CARDS DE CARGA */
.etl-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
    gap: 20px;
}

.etl-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 16px;
    box-shadow: 0 4px 16px -6px rgba(15, 23, 42, 0.06);
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.etl-card:hover {
    border-color: #cbd5e1;
    box-shadow: 0 8px 22px -8px rgba(15, 23, 42, 0.1);
}

.etl-card-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
}

.etl-card-title-wrap {
    display: flex;
    align-items: center;
    gap: 12px;
}

.etl-card-icon {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.icon-blue {
    background: rgba(37, 99, 235, 0.1);
    color: #1d4ed8;
}

.icon-amber {
    background: rgba(217, 119, 6, 0.12);
    color: #b45309;
}

.etl-card h4 {
    font-size: 0.98rem;
    font-weight: 700;
    color: #0f172a;
    margin: 0;
}

.etl-card-sub {
    display: block;
    font-size: 0.77rem;
    color: #64748b;
    margin-top: 2px;
}

/* BOX DE AGENDAMENTO + INPUT NUMÉRICO LIVRE */
.sched-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 12px;
    display: flex;
    flex-direction: column;
    gap: 10px;
}

.sched-controls {
    display: flex;
    gap: 8px;
    align-items: center;
}

.input-unit-wrap {
    flex: 1;
    display: flex;
    align-items: center;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    overflow: hidden;
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.input-unit-wrap:focus-within {
    border-color: #2563eb;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
}

.sched-input {
    width: 100%;
    border: none;
    outline: none;
    padding: 8px 10px;
    font-size: 0.86rem;
    font-weight: 600;
    color: #0f172a;
    background: transparent;
}

.input-unit-suffix {
    padding: 0 10px;
    font-size: 0.76rem;
    font-weight: 600;
    color: #64748b;
    background: #f1f5f9;
    border-left: 1px solid #e2e8f0;
    align-self: stretch;
    display: flex;
    align-items: center;
}

/* PAINEL DO RELÓGIO DIGITAL CLEAN */
.sched-clock-clean {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 12px 14px;
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.sched-clock-clean-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
}

.sched-clock-clean-label {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    color: #64748b;
}

.clock-live-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #2563eb;
    box-shadow: 0 0 6px rgba(37, 99, 235, 0.55);
    animation: pulseClockDot 1.4s infinite ease-in-out;
    flex-shrink: 0;
}

.clock-live-dot.dot-amber {
    background: #d97706;
    box-shadow: 0 0 6px rgba(217, 119, 6, 0.55);
}

.clock-live-dot.dot-running {
    background: #059669;
    box-shadow: 0 0 8px rgba(5, 150, 105, 0.65);
}

@keyframes pulseClockDot {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.35); opacity: 0.4; }
}

.sched-clock-digits-clean {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 2.15rem;
    font-weight: 800;
    letter-spacing: 0.06em;
    color: #0f172a;
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
}

.sched-clock-digits-clean.digits-running {
    color: #059669;
}

.sched-rem-pill {
    font-size: 0.72rem;
    font-weight: 700;
    padding: 3px 9px;
    border-radius: 999px;
    background: rgba(37, 99, 235, 0.1);
    color: #1d4ed8;
    border: 1px solid rgba(37, 99, 235, 0.24);
}

.sched-rem-pill.pill-amber {
    background: rgba(217, 119, 6, 0.12);
    color: #b45309;
    border-color: rgba(217, 119, 6, 0.28);
}

.sched-pct-sub {
    font-size: 0.72rem;
    color: #64748b;
    font-weight: 600;
}

.sched-progress-track {
    width: 100%;
    height: 7px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
}

.sched-progress-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.8s linear;
}

.fill-blue {
    background: linear-gradient(90deg, #2563eb, #38bdf8);
}

.fill-amber {
    background: linear-gradient(90deg, #d97706, #fbbf24);
}

.bar-indeterminate {
    background: linear-gradient(90deg, #059669, #34d399, #059669);
    background-size: 200% 100%;
    animation: shimmerExec 1.2s infinite linear;
}

@keyframes shimmerExec {
    0% { background-position: 200% 0; }
    100% { background-position: -200% 0; }
}

.sched-meta {
    font-size: 0.75rem;
    color: #64748b;
}

.sched-badge {
    font-size: 0.68rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
    letter-spacing: 0.03em;
    white-space: nowrap;
}

.sched-on {
    background: rgba(16, 185, 129, 0.14);
    color: #059669;
    border: 1px solid rgba(16, 185, 129, 0.32);
}

.sched-off {
    background: #f1f5f9;
    color: #475569;
    border: 1px solid #e2e8f0;
}

/* BOTÕES MODERNOS COMPACTOS */
.etl-card-footer {
    display: flex;
    justify-content: flex-end;
    padding-top: 2px;
}

.btn-etl-sched {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    padding: 8px 13px;
    border-radius: 8px;
    font-size: 0.8rem;
    font-weight: 600;
    cursor: pointer;
    border: 1px solid transparent;
    transition: all 0.16s ease;
    white-space: nowrap;
}

.btn-sched-activate {
    background: #ffffff;
    color: #1e293b;
    border-color: #cbd5e1;
}

.btn-sched-activate:hover {
    background: #f1f5f9;
    border-color: #94a3b8;
}

.btn-sched-stop {
    background: rgba(239, 68, 68, 0.1);
    color: #dc2626;
    border-color: rgba(239, 68, 68, 0.3);
}

.btn-sched-stop:hover {
    background: #dc2626;
    color: #ffffff;
}

.btn-etl-run {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 7px;
    padding: 8px 16px;
    border-radius: 8px;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    border: none;
    transition: all 0.18s ease;
}

.btn-etl-run:disabled {
    opacity: 0.65;
    cursor: not-allowed;
}

.btn-run-primary {
    background: #1d4ed8;
    color: #ffffff;
    box-shadow: 0 2px 8px rgba(29, 78, 216, 0.25);
}

.btn-run-primary:hover:not(:disabled) {
    background: #1e40af;
    transform: translateY(-1px);
}

.btn-run-amber {
    background: #d97706;
    color: #ffffff;
    box-shadow: 0 2px 8px rgba(217, 119, 6, 0.25);
}

.btn-run-amber:hover:not(:disabled) {
    background: #b45309;
    transform: translateY(-1px);
}

/* TERMINAL DEDICADO */
.dev-console-wrap {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #1e293b;
    background: #0b1120;
    box-shadow: 0 12px 28px -10px rgba(2, 6, 23, 0.55);
}

.dev-console-header {
    background: #111827;
    padding: 10px 14px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid #1f2937;
    gap: 10px;
}

.dev-console-dots {
    display: flex;
    align-items: center;
    gap: 7px;
}

.dot-red, .dot-yellow, .dot-green {
    width: 10px;
    height: 10px;
    border-radius: 50%;
    display: inline-block;
}
.dot-red { background: #ef4444; }
.dot-yellow { background: #f59e0b; }
.dot-green { background: #10b981; }

.dev-console-title {
    margin-left: 8px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.75rem;
    font-weight: 700;
    color: #38bdf8;
    letter-spacing: 0.04em;
}

.dev-console-actions {
    display: flex;
    align-items: center;
    gap: 12px;
}

.term-autoscroll {
    font-size: 0.75rem;
    color: #94a3b8;
    display: flex;
    align-items: center;
    gap: 5px;
    cursor: pointer;
}

.btn-term {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: #1e293b;
    color: #e2e8f0;
    border: 1px solid #334155;
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 0.75rem;
    cursor: pointer;
}
.btn-term:hover { background: #334155; }

.dev-terminal-body {
    height: 400px;
    overflow-y: auto;
    padding: 14px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.8rem;
    line-height: 1.55;
}

.term-line {
    white-space: pre-wrap;
    word-break: break-word;
    margin-bottom: 3px;
}
.term-info { color: #cbd5e1; }
.term-success { color: #34d399; }
.term-warn { color: #fbbf24; }
.term-error { color: #f87171; }

/* CONSOLE SQL DEDICADO */
.sql-console-wrap {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.sql-console-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
}

.sql-header-left {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.sql-readonly-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-size: 0.7rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(245, 158, 11, 0.14);
    color: #b45309;
    border: 1px solid rgba(245, 158, 11, 0.35);
}

.sql-hint-tip {
    font-size: 0.76rem;
    color: var(--text-muted);
}

.sql-toolbar {
    display: flex;
    align-items: center;
    gap: 8px;
}

.sql-tables-pills {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 6px;
}

.sql-table-pill {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.72rem;
    padding: 3px 9px;
    border-radius: 6px;
    background: #f1f5f9;
    color: #1e293b;
    border: 1px solid #cbd5e1;
    cursor: pointer;
    transition: all 0.15s ease;
}

.sql-table-pill:hover {
    background: #0f172a;
    color: #38bdf8;
    border-color: #0f172a;
}

.sql-editor-box {
    border-radius: 10px;
    overflow: hidden;
    border: 1px solid #334155;
}

.sql-editor-box .CodeMirror {
    height: 150px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.85rem;
    line-height: 1.5;
}

.CodeMirror-hints {
    z-index: 99999 !important;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.82rem;
    border-radius: 8px;
    box-shadow: 0 10px 25px rgba(15, 23, 42, 0.35);
}

.sql-feedback {
    font-size: 0.8rem;
    font-weight: 600;
    padding: 8px 12px;
    border-radius: 8px;
}

.sql-ok {
    background: rgba(16, 185, 129, 0.12);
    color: #047857;
    border: 1px solid rgba(16, 185, 129, 0.3);
}

.sql-err {
    background: rgba(239, 68, 68, 0.12);
    color: #b91c1c;
    border: 1px solid rgba(239, 68, 68, 0.3);
}

.sql-result-wrap {
    max-height: 360px;
    overflow: auto;
    border: 1px solid var(--border-color);
    border-radius: 10px;
    background: #ffffff;
}

.sql-result-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.79rem;
}

.sql-result-table th {
    position: sticky;
    top: 0;
    background: #f1f5f9;
    color: #0f172a;
    font-weight: 700;
    text-align: left;
    padding: 8px 12px;
    border-bottom: 1px solid var(--border-color);
}

.sql-result-table td {
    padding: 7px 12px;
    border-bottom: 1px solid #f1f5f9;
    color: #334155;
    white-space: nowrap;
}

.sql-result-table tr:hover td {
    background: #f8fafc;
}
```

### Arquivo: `app/views/css/mapa_assistencial.css`
```css
/* ==========================================================================
   MAPA ASSISTENCIAL (MENU PREMIUM + ESTRUTURA POR ANDAR + MATRIZ DE CRITICIDADE)
   ========================================================================== */

.mapa-toolbar-premium {
    background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
    border: 1px solid #dbe4f0;
    border-radius: 18px;
    padding: 18px 20px;
    margin-bottom: 18px;
    display: flex;
    flex-direction: column;
    gap: 14px;
    box-shadow: 0 10px 28px -12px rgba(15, 23, 42, 0.12), inset 0 1px 0 #ffffff;
}

.mapa-header-row {
    width: 100%;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding-bottom: 13px;
    border-bottom: 1px solid #e2e8f0;
}

.mapa-view-switcher {
    display: inline-flex;
    background: #0f172a;
    padding: 4px;
    border-radius: 13px;
    gap: 4px;
    box-shadow: 0 6px 16px rgba(15, 23, 42, 0.18);
}

.mapa-view-btn {
    border: none;
    background: transparent;
    color: #94a3b8;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 8px 14px;
    border-radius: 9px;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 7px;
    transition: all 0.18s ease;
}

.mapa-view-btn:hover {
    color: #ffffff;
}

.mapa-view-btn.active {
    background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
    color: #ffffff;
    box-shadow: 0 3px 10px rgba(37, 99, 235, 0.42);
}

/* BARRA DE FILTROS PREMIUM */
.mapa-filtros-premium-bar {
    width: 100%;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
}

.mapa-filter-pill-group {
    display: inline-flex;
    background: #eef2f6;
    padding: 4px;
    border-radius: 12px;
    border: 1px solid #dce4ee;
    gap: 3px;
}

.mapa-comp-btn {
    border: none;
    background: transparent;
    color: #475569;
    font-size: 0.79rem;
    font-weight: 700;
    padding: 7px 14px;
    border-radius: 9px;
    cursor: pointer;
    transition: all 0.18s ease;
}

.mapa-comp-btn:hover {
    color: #1e3a8a;
}

.mapa-comp-btn.active {
    background: #1e3a8a;
    color: #ffffff;
    box-shadow: 0 3px 10px rgba(30, 58, 138, 0.28);
}

.mapa-filtros-controls {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
}

.mapa-premium-input,
.mapa-premium-select {
    height: 36px;
    padding: 0 12px;
    border-radius: 11px;
    border: 1px solid #cbd5e1;
    background: #ffffff;
    color: #0f172a;
    font-size: 0.8rem;
    font-weight: 600;
    outline: none;
    transition: border-color 0.16s ease, box-shadow 0.16s ease;
}

.mapa-premium-input:focus,
.mapa-premium-select:focus {
    border-color: #2563eb;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
}

.mapa-search-wrap {
    position: relative;
    display: inline-flex;
    align-items: center;
}

.mapa-search-wrap svg {
    position: absolute;
    left: 11px;
    color: #64748b;
    pointer-events: none;
}

.mapa-premium-search {
    height: 36px;
    width: 185px;
    padding: 0 12px 0 32px;
    border-radius: 11px;
    border: 1px solid #cbd5e1;
    background: #ffffff;
    color: #0f172a;
    font-size: 0.8rem;
    font-weight: 600;
    outline: none;
    transition: border-color 0.16s ease, box-shadow 0.16s ease, width 0.2s ease;
}

.mapa-premium-search:focus {
    width: 215px;
    border-color: #2563eb;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
}

.mapa-btn-refresh {
    height: 36px;
    padding: 0 15px;
    border: none;
    border-radius: 11px;
    background: linear-gradient(135deg, #1d4ed8 0%, #1e3a8a 100%);
    color: #ffffff;
    font-size: 0.8rem;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    cursor: pointer;
    box-shadow: 0 4px 12px rgba(29, 78, 216, 0.26);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.mapa-btn-refresh:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 16px rgba(29, 78, 216, 0.34);
}

/* ==========================================================================
   MODO 1: FACHADA DO PRÉDIO (ESTRUTURA POR ANDAR E BLOCO)
   ========================================================================== */
.predio-wrapper {
    background: #e2e8f0;
    border: 3px solid #cbd5e1;
    border-radius: 20px;
    overflow: hidden;
    box-shadow: 0 20px 45px -18px rgba(15, 23, 42, 0.28);
    margin-bottom: 28px;
}

.predio-roof-banner {
    background: linear-gradient(180deg, #ffffff 0%, #f1f5f9 100%);
    border-bottom: 4px solid #1e3a8a;
    padding: 18px 24px;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 14px;
    text-align: center;
}

.predio-roof-cross {
    width: 44px;
    height: 44px;
    border-radius: 12px;
    background: #1e3a8a;
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.5rem;
    font-weight: 900;
    box-shadow: 0 6px 14px rgba(30, 58, 138, 0.28);
    flex-shrink: 0;
}

.predio-roof-title {
    font-size: 1.35rem;
    font-weight: 900;
    color: #1e3a8a;
    letter-spacing: 0.02em;
    line-height: 1.1;
}

.predio-roof-sub {
    font-size: 0.78rem;
    font-weight: 800;
    color: #334155;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    margin-top: 2px;
}

.predio-andares-stack {
    display: flex;
    flex-direction: column;
    gap: 6px;
    padding: 10px;
    background: #cbd5e1;
}

.predio-andar-row {
    display: grid;
    grid-template-columns: 112px minmax(0, 1fr);
    gap: 8px;
    align-items: stretch;
}

@media (max-width: 820px) {
    .predio-andar-row {
        grid-template-columns: 1fr;
    }
}

.andar-badge-col {
    border-radius: 12px;
    padding: 12px 8px;
    color: #ffffff;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    font-weight: 900;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.25), 0 4px 10px rgba(15, 23, 42, 0.18);
    background: linear-gradient(160deg, #1e3a8a 0%, #172554 100%);
}

.andar-badge-col.is-terreo {
    background: linear-gradient(160deg, #b45309 0%, #78350f 100%);
}

.andar-badge-col.is-subsolo {
    background: linear-gradient(160deg, #b91c1c 0%, #7f1d1d 100%);
}

.andar-badge-num {
    font-size: 1.15rem;
    line-height: 1.1;
    letter-spacing: -0.02em;
}

.andar-badge-sub {
    font-size: 0.65rem;
    opacity: 0.85;
    margin-top: 4px;
    font-weight: 700;
}

.andar-blocos-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
    gap: 8px;
}

.predio-bloco-box {
    background: #1e293b;
    border-radius: 12px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    border: 1px solid rgba(255, 255, 255, 0.12);
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.14);
}

.bloco-header-bar {
    padding: 6px 12px;
    font-size: 0.74rem;
    font-weight: 900;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #ffffff;
    text-align: center;
    background: #1e3a8a;
}

.bloco-header-bar.bl-BLOCO_A { background: linear-gradient(90deg, #1e3a8a, #1d4ed8); }
.bloco-header-bar.bl-BLOCO_B { background: linear-gradient(90deg, #365314, #4d7c0f); }
.bloco-header-bar.bl-BLOCO_C { background: linear-gradient(90deg, #9a3412, #c2410c); }
.bloco-header-bar.bl-BLOCO_D { background: linear-gradient(90deg, #581c87, #7e22ce); }
.bloco-header-bar.bl-BLOCO_E { background: linear-gradient(90deg, #115e59, #0f766e); }
.bloco-header-bar.bl-EMERGENCIA { background: linear-gradient(90deg, #991b1b, #dc2626); }
.bloco-header-bar.bl-CENTRO_CIRURGICO { background: linear-gradient(90deg, #065f46, #059669); }
.bloco-header-bar.bl-UTI { background: linear-gradient(90deg, #312e81, #4338ca); }
.bloco-header-bar.bl-GERAL { background: linear-gradient(90deg, #334155, #475569); }

.bloco-unidades-list {
    padding: 8px;
    display: flex;
    flex-direction: column;
    gap: 7px;
    flex: 1;
    background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);
}

.unidade-room-card {
    background: #ffffff;
    border: 1.5px solid #cbd5e1;
    border-left-width: 5px;
    border-radius: 10px;
    padding: 9px 11px;
    cursor: pointer;
    transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
    display: flex;
    flex-direction: column;
    gap: 6px;
}

.unidade-room-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 18px rgba(15, 23, 42, 0.12);
}

.unidade-room-card.risco-BAIXO { border-left-color: #10b981; }
.unidade-room-card.risco-MEDIO { border-left-color: #f59e0b; background: #fffbeb; }
.unidade-room-card.risco-ALTO  { border-left-color: #ef4444; background: #fef2f2; }
.unidade-room-card.risco-PENDENTE { border-left-color: #94a3b8; background: #f8fafc; opacity: 0.92; }

.room-top-line {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 6px;
}

.room-name {
    font-size: 0.78rem;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.25;
}

.room-badge {
    font-size: 0.64rem;
    font-weight: 800;
    padding: 2px 7px;
    border-radius: 999px;
    white-space: nowrap;
    flex-shrink: 0;
}

.room-badge.ok { background: #d1fae5; color: #065f46; }
.room-badge.warn { background: #fef3c7; color: #92400e; }
.room-badge.crit { background: #fee2e2; color: #991b1b; }
.room-badge.pend { background: #e2e8f0; color: #475569; }

.room-conduta-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 8px;
    border-radius: 7px;
    background: #eff6ff;
    border: 1px solid #93c5fd;
    color: #1e40af;
    font-size: 0.68rem;
    font-weight: 700;
    line-height: 1.2;
}

.room-metrics-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 4px;
    background: rgba(241, 245, 249, 0.85);
    border-radius: 7px;
    padding: 5px 6px;
    text-align: center;
}

.room-metric-cell span {
    display: block;
    font-size: 0.6rem;
    font-weight: 700;
    color: #64748b;
    text-transform: uppercase;
}

.room-metric-cell strong {
    font-size: 0.78rem;
    font-weight: 800;
    color: #0f172a;
    font-variant-numeric: tabular-nums;
}

.room-progress-bar {
    width: 100%;
    height: 5px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
}

.room-progress-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.3s ease;
}

/* ==========================================================================
   MODO 2: MATRIZ DE CRITICIDADE (NOME COMPLETO DO CC EM 2 LINHAS + BARRAS)
   ========================================================================== */
.matriz-board-card {
    background: #0f172a;
    border: 1px solid #1e293b;
    border-radius: 18px;
    padding: 18px 20px;
    box-shadow: 0 18px 38px -15px rgba(15, 23, 42, 0.45);
    color: #f8fafc;
}

.matriz-board-header {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding-bottom: 14px;
    margin-bottom: 16px;
    border-bottom: 1px solid rgba(148, 163, 184, 0.16);
}

.matriz-board-kicker {
    display: block;
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    color: #38bdf8;
}

.matriz-board-title {
    margin: 2px 0 0 0;
    font-size: 1.05rem;
    font-weight: 800;
    color: #ffffff;
}

.matriz-dots-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(168px, 1fr));
    gap: 10px;
}

.matriz-dot-node {
    appearance: none;
    background: #162033;
    border: 1.5px solid #334155;
    border-radius: 14px;
    padding: 10px 10px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    cursor: pointer;
    transition: transform 0.14s ease, box-shadow 0.14s ease, border-color 0.14s ease;
    text-align: center;
}

.matriz-dot-node:hover {
    transform: translateY(-2px) scale(1.02);
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.42);
    z-index: 2;
}

.matriz-dot-node.is-below-75 {
    opacity: 0.48;
}

.dot-node-top {
    display: inline-flex;
    align-items: center;
    gap: 5px;
}

.dot-circle-indicator {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    display: inline-block;
    flex-shrink: 0;
}

.dot-risk-tag {
    font-size: 0.62rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.03em;
}

.dot-cols-stage {
    width: 100%;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6px;
    background: rgba(15, 23, 42, 0.65);
    border: 1px solid rgba(148, 163, 184, 0.14);
    border-radius: 9px;
    padding: 6px 6px 5px 6px;
}

.dot-cols-stage.single-col {
    grid-template-columns: 1fr;
}

.dot-cols-stage.single-col .dot-col-track {
    width: 24px;
}

.dot-col-box {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 3px;
}

.dot-col-val {
    font-size: 0.74rem;
    font-weight: 800;
    font-variant-numeric: tabular-nums;
    line-height: 1;
}

.dot-col-track {
    width: 16px;
    height: 36px;
    background: rgba(30, 41, 59, 0.95);
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 5px;
    display: flex;
    align-items: flex-end;
    overflow: hidden;
    padding: 1px;
}

.dot-col-fill {
    width: 100%;
    border-radius: 3px;
    transition: height 0.3s ease;
}

.dot-col-lbl {
    font-size: 0.54rem;
    font-weight: 800;
    color: #94a3b8;
    letter-spacing: 0.03em;
    line-height: 1;
}

.dot-node-label {
    font-size: 0.7rem;
    font-weight: 700;
    color: #f1f5f9;
    line-height: 1.25;
    width: 100%;
    min-height: 2.5em;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
    word-break: break-word;
}

.matriz-conduta-pill {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 3px 8px;
    border-radius: 999px;
    background: rgba(37, 99, 235, 0.28);
    border: 1px solid rgba(96, 165, 250, 0.65);
    color: #93c5fd;
    font-size: 0.63rem;
    font-weight: 800;
    letter-spacing: 0.02em;
    width: 100%;
    margin-top: 2px;
}

/* BORDA DO CARTÃO COERENTE COM A CLASSIFICAÇÃO EXIBIDA NO TOPO */
.matriz-dot-node.risco-borda-ALTO {
    border-color: rgba(239, 68, 68, 0.85);
    box-shadow: inset 0 0 0 1px rgba(239, 68, 68, 0.24);
}

.matriz-dot-node.risco-borda-MEDIO {
    border-color: rgba(245, 158, 11, 0.82);
    box-shadow: inset 0 0 0 1px rgba(245, 158, 11, 0.2);
}

.matriz-dot-node.risco-borda-BAIXO {
    border-color: rgba(16, 185, 129, 0.78);
    box-shadow: inset 0 0 0 1px rgba(16, 185, 129, 0.18);
}

.matriz-dot-node.risco-borda-PENDENTE {
    background: rgba(30, 41, 59, 0.55);
    border-color: #334155;
    opacity: 0.75;
}

/* ==========================================================================
   MODAL DE REGISTRO DE OCORRÊNCIA (CHECKBOXES & RADIOS)
   ========================================================================== */
.ro-check-card,
.ro-radio-row {
    display: flex;
    align-items: center;
    gap: 9px;
    padding: 10px 12px;
    border-radius: 10px;
    background: #ffffff;
    border: 1.5px solid #cbd5e1;
    font-size: 0.84rem;
    font-weight: 700;
    color: #0f172a;
    cursor: pointer;
    transition: all 0.15s ease;
}

.ro-check-card:hover,
.ro-radio-row:hover {
    border-color: #2563eb;
    background: #eff6ff;
}

.ro-check-card:has(input:checked),
.ro-radio-row:has(input:checked) {
    border-color: #1d4ed8;
    background: #eff6ff;
    color: #1e3a8a;
}

.ro-check-card input[type="checkbox"],
.ro-radio-row input[type="radio"] {
    width: 16px;
    height: 16px;
    accent-color: #1d4ed8;
    cursor: pointer;
    flex-shrink: 0;
}

/* ==========================================================================
   ESTADO ADEQUADO (5,5 ATÉ 6,5) — EXCLUSIVO DA VISÃO INTEGRADO (GESTOR)
   ========================================================================== */
.unidade-room-card.risco-ADEQUADO {
    border-left-color: #2563eb;
    background: #eff6ff;
}

.room-badge.info {
    background: #dbeafe;
    color: #1e40af;
}

.matriz-dot-node.risco-borda-ADEQUADO {
    border-color: rgba(37, 99, 235, 0.8);
    box-shadow: inset 0 0 0 1px rgba(37, 99, 235, 0.22);
}
```

### Arquivo: `app/views/css/programacao_assistencial.css`
```css
/* PROGRAMAÇÃO ASSISTENCIAL — LAYOUT CLEAN COM PROGRESSO VERDE E CARDS */
.prog-wrapper {
    max-width: 960px;
    margin: 0 auto;
}

.prog-card-main {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 18px;
    padding: 24px 28px;
    box-shadow: 0 6px 24px -8px rgba(15, 23, 42, 0.07);
}

.prog-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 14px;
    padding-bottom: 18px;
    border-bottom: 1px solid #f1f5f9;
}

.prog-header-left {
    display: flex;
    align-items: center;
    gap: 12px;
}

.prog-header-icon {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    background: rgba(16, 185, 129, 0.12);
    color: #059669;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.prog-title {
    margin: 0;
    font-size: 1.18rem;
    font-weight: 800;
    color: #0f172a;
}

.prog-subtitle {
    margin: 2px 0 0 0;
    font-size: 0.8rem;
    color: #64748b;
}

.prog-header-actions {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.prog-sync-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 6px 12px;
    border-radius: 999px;
    background: #f0fdf4;
    border: 1px solid #bbf7d0;
    color: #15803d;
    font-size: 0.75rem;
    font-weight: 700;
}

.prog-sync-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #16a34a;
}

/* BARRA DE PROGRESSO VERDE EM PORCENTAGEM */
.prog-progress-wrap {
    margin-top: 18px;
    padding: 14px 16px;
    border-radius: 14px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
}

.prog-progress-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 8px;
}

.prog-progress-label {
    font-size: 0.82rem;
    font-weight: 700;
    color: #0f172a;
}

.prog-progress-badge {
    font-size: 0.75rem;
    font-weight: 800;
    color: #059669;
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    padding: 3px 10px;
    border-radius: 999px;
}

.prog-progress-track {
    width: 100%;
    height: 8px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
}

.prog-progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #10b981, #059669);
    border-radius: 999px;
    transition: width 0.3s ease;
}

.prog-edit-banner {
    margin-top: 14px;
    padding: 10px 14px;
    border-radius: 10px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1e40af;
    font-size: 0.8rem;
    font-weight: 600;
}

.prog-section {
    padding: 20px 0;
}

.prog-section-title {
    font-size: 0.98rem;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 14px;
}

.prog-grid-step1 {
    display: grid;
    grid-template-columns: 2fr 1.1fr 1.3fr;
    gap: 14px;
    align-items: end;
}

.prog-grid-2-step2 {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 16px;
    align-items: start;
}

@media (max-width: 780px) {
    .prog-grid-step1,
    .prog-grid-2-step2 {
        grid-template-columns: 1fr;
    }
}

.prog-field {
    display: flex;
    flex-direction: column;
    gap: 6px;
}

.prog-field label {
    font-size: 0.8rem;
    font-weight: 600;
    color: #475569;
}

.prog-input-pill {
    width: 100%;
    padding: 10px 14px;
    border-radius: 999px;
    border: 1px solid #cbd5e1;
    background: #ffffff;
    font-size: 0.88rem;
    font-weight: 600;
    color: #0f172a;
    outline: none;
    transition: border-color 0.15s ease, box-shadow 0.15s ease, background-color 0.15s ease;
}

.prog-input-pill:focus {
    border-color: #10b981;
    box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.14);
}

/* DESTAQUE EM VERMELHO PARA CAMPOS NÃO PREENCHIDOS */
@keyframes progShakeError {
    0%, 100% { transform: translateX(0); }
    25% { transform: translateX(-4px); }
    75% { transform: translateX(4px); }
}

.prog-field-error {
    border-color: #ef4444 !important;
    background-color: #fef2f2 !important;
    box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.18) !important;
    animation: progShakeError 0.25s ease;
}

.prog-turno-switch {
    display: inline-flex;
    background: #f1f5f9;
    padding: 4px;
    border-radius: 999px;
    border: 1px solid #e2e8f0;
    gap: 4px;
}

.prog-turno-btn {
    flex: 1;
    border: none;
    background: transparent;
    padding: 7px 12px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 700;
    color: #64748b;
    cursor: pointer;
    transition: all 0.16s ease;
}

.prog-turno-btn.active {
    background: #ffffff;
    color: #0f172a;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.08);
}

/* AUTOCOMPLETE ENFERMEIRO */
.prog-autocomplete-wrap {
    position: relative;
    width: 100%;
}

.prog-autocomplete-results {
    display: none;
    position: absolute;
    top: calc(100% + 4px);
    left: 0;
    right: 0;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 14px;
    box-shadow: 0 12px 28px -6px rgba(15, 23, 42, 0.16);
    max-height: 220px;
    overflow-y: auto;
    z-index: 50;
}

.prog-autocomplete-item {
    padding: 10px 14px;
    cursor: pointer;
    border-bottom: 1px solid #f1f5f9;
    display: flex;
    flex-direction: column;
    gap: 2px;
}

.prog-autocomplete-item:last-child {
    border-bottom: none;
}

.prog-autocomplete-item:hover {
    background: #ecfdf5;
}

.prog-autocomplete-item strong {
    font-size: 0.84rem;
    color: #0f172a;
}

.prog-autocomplete-item span {
    font-size: 0.74rem;
    color: #64748b;
}

.prog-chips-list {
    display: flex;
    flex-direction: column;
    gap: 6px;
    margin-top: 8px;
}

.prog-enf-chip {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding: 8px 12px;
    border-radius: 12px;
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
}

.prog-enf-chip strong {
    display: block;
    font-size: 0.82rem;
    color: #065f46;
}

.prog-enf-chip span {
    display: block;
    font-size: 0.72rem;
    color: #059669;
}

.prog-enf-chip button {
    border: none;
    background: rgba(6, 95, 70, 0.1);
    color: #065f46;
    width: 24px;
    height: 24px;
    border-radius: 50%;
    font-size: 1rem;
    font-weight: 800;
    line-height: 1;
    cursor: pointer;
    flex-shrink: 0;
}

.prog-enf-chip button:hover {
    background: #dc2626;
    color: #ffffff;
}

/* CARDS DE ESCOLHA DE REMANEJAMENTO */
.prog-rem-choice-card {
    position: relative;
    cursor: pointer;
}

.prog-rem-choice-card.is-locked {
    opacity: 0.45;
    pointer-events: none;
    cursor: not-allowed;
}

.prog-rem-choice-card input[type="radio"] {
    position: absolute;
    opacity: 0;
    pointer-events: none;
}

.prog-rem-choice-body {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 14px 16px;
    border-radius: 14px;
    border: 1.5px solid #e2e8f0;
    background: #ffffff;
    transition: all 0.16s ease;
}

.prog-rem-choice-card:hover .prog-rem-choice-body {
    border-color: #94a3b8;
    background: #f8fafc;
}

.prog-rem-choice-card.choice-neutral input[type="radio"]:checked + .prog-rem-choice-body {
    border-color: #475569;
    background: #f1f5f9;
    box-shadow: 0 4px 12px -2px rgba(71, 85, 105, 0.15);
}

.prog-rem-choice-card.choice-out input[type="radio"]:checked + .prog-rem-choice-body {
    border-color: #ef4444;
    background: #fef2f2;
    box-shadow: 0 4px 14px -2px rgba(239, 68, 68, 0.22);
}

.prog-rem-choice-card.choice-in input[type="radio"]:checked + .prog-rem-choice-body {
    border-color: #10b981;
    background: #ecfdf5;
    box-shadow: 0 4px 14px -2px rgba(16, 185, 129, 0.22);
}

.prog-rem-choice-card.choice-he input[type="radio"]:checked + .prog-rem-choice-body {
    border-color: #2563eb;
    background: #eff6ff;
    box-shadow: 0 4px 14px -2px rgba(37, 99, 235, 0.22);
}

.prog-rem-choice-icon {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.prog-rem-choice-icon.icon-neutral { background: #f1f5f9; color: #475569; }
.prog-rem-choice-icon.icon-out { background: #fee2e2; color: #dc2626; }
.prog-rem-choice-icon.icon-in { background: #d1fae5; color: #059669; }
.prog-rem-choice-icon.icon-he { background: #dbeafe; color: #1d4ed8; }

.prog-rem-choice-body strong {
    display: block;
    font-size: 0.9rem;
    color: #0f172a;
}

.prog-rem-choice-body span {
    display: block;
    font-size: 0.74rem;
    color: #64748b;
    margin-top: 1px;
}

/* BOTÕES VETORIAIS DE ADICIONAR / CONFIRMADO NOS CARDS */
.prog-card-action-btn {
    width: 100%;
    height: 40px;
    border-radius: 999px;
    border: none;
    font-size: 0.84rem;
    font-weight: 700;
    color: #ffffff;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    cursor: pointer;
    transition: all 0.18s ease;
}

.prog-card-action-btn.btn-state-out {
    background: linear-gradient(135deg, #dc2626 0%, #ef4444 100%);
    box-shadow: 0 4px 12px -2px rgba(220, 38, 38, 0.32);
}

.prog-card-action-btn.btn-state-out:hover {
    background: linear-gradient(135deg, #b91c1c 0%, #dc2626 100%);
}

.prog-card-action-btn.btn-state-in {
    background: linear-gradient(135deg, #059669 0%, #10b981 100%);
    box-shadow: 0 4px 12px -2px rgba(5, 150, 105, 0.32);
}

.prog-card-action-btn.btn-state-in:hover {
    background: linear-gradient(135deg, #047857 0%, #059669 100%);
}

.prog-card-action-btn.btn-state-confirmed {
    background: linear-gradient(135deg, #1e3a8a 0%, #1d4ed8 100%) !important;
    box-shadow: 0 4px 12px -2px rgba(30, 58, 138, 0.32) !important;
}

/* PAINEL DESTACADO DE HORA EXTRA / REMANEJAMENTO */
.prog-remanejamento-box {
    margin-top: 14px;
    padding: 18px;
    border-radius: 16px;
    border: 1.5px solid #e2e8f0;
    background: #f8fafc;
}

.prog-remanejamento-box.mode-he {
    background: #f8fbff;
    border-color: #bfdbfe;
}

.prog-rem-box-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 14px;
}

.prog-mode-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 12px;
    border-radius: 999px;
    font-size: 0.73rem;
    font-weight: 800;
    letter-spacing: 0.03em;
}

.prog-mode-badge.badge-he {
    background: #dbeafe;
    color: #1e40af;
    border: 1px solid #93c5fd;
}

.prog-rem-hint {
    font-size: 0.76rem;
    color: #64748b;
    font-weight: 500;
}

.prog-control-h {
    height: 42px;
    box-sizing: border-box;
}

/* LISTA DE MOVIMENTAÇÕES ADICIONADAS */
.prog-lista-header {
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.03em;
    color: #64748b;
    margin-bottom: 8px;
}

.prog-rem-items {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.prog-rem-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 11px 14px;
    border-radius: 12px;
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-left-width: 4px;
}

.prog-rem-row.row-out { border-left-color: #ef4444; background: #fffafa; }
.prog-rem-row.row-in { border-left-color: #10b981; background: #f6fef9; }

.prog-rem-row-left {
    display: flex;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
}

.prog-rem-tag {
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 0.73rem;
    font-weight: 800;
    white-space: nowrap;
}

.prog-rem-tag.tag-out { background: #fee2e2; color: #b91c1c; }
.prog-rem-tag.tag-in { background: #d1fae5; color: #065f46; }

.prog-rem-dest {
    font-size: 0.85rem;
    color: #1e293b;
}

.prog-btn-del {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    color: #64748b;
    cursor: pointer;
    width: 32px;
    height: 32px;
    border-radius: 8px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    transition: all 0.15s ease;
}

.prog-btn-del:hover {
    color: #dc2626;
    border-color: #fca5a5;
    background: #fef2f2;
}

/* RESUMO (STEP 4) */
.prog-resumo-contexto {
    display: grid;
    grid-template-columns: 1.5fr 1fr 1.5fr;
    gap: 12px;
}

@media (max-width: 780px) {
    .prog-resumo-contexto {
        grid-template-columns: 1fr;
    }
}

.prog-resumo-lbl {
    display: block;
    font-size: 0.71rem;
    font-weight: 700;
    text-transform: uppercase;
    color: #059669;
}

.prog-resumo-contexto strong {
    display: block;
    font-size: 0.86rem;
    color: #0f172a;
    margin-top: 2px;
}

.prog-equipe-cards {
    margin-top: 14px;
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 12px;
}

.prog-mini-stat {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 12px 14px;
}

.prog-mini-stat.stat-highlight {
    background: #ecfdf5;
    border-color: #a7f3d0;
}

.prog-mini-lbl {
    display: block;
    font-size: 0.75rem;
    color: #64748b;
    font-weight: 600;
}

.prog-mini-val {
    display: block;
    font-size: 1.35rem;
    font-weight: 800;
    color: #0f172a;
    margin-top: 4px;
}

.val-red { color: #dc2626; }
.val-green { color: #059669; }
.val-blue { color: #059669; }

.prog-kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 12px;
}

.prog-kpi-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 14px 16px;
}

.prog-kpi-lbl {
    display: block;
    font-size: 0.76rem;
    color: #64748b;
    font-weight: 600;
}

.prog-kpi-val {
    display: block;
    font-size: 1.45rem;
    font-weight: 800;
    color: #0f172a;
    margin-top: 4px;
}

.prog-ocupacao-bar-wrap {
    margin-top: 16px;
}

.prog-ocupacao-top {
    display: flex;
    justify-content: space-between;
    font-size: 0.8rem;
    font-weight: 600;
    color: #475569;
    margin-bottom: 6px;
}

.prog-ocupacao-track {
    width: 100%;
    height: 10px;
    background: #e2e8f0;
    border-radius: 999px;
    overflow: hidden;
}

.prog-ocupacao-fill {
    height: 100%;
    background: #10b981;
    border-radius: 999px;
    transition: width 0.35s ease;
}

.prog-footer-actions {
    display: flex;
    justify-content: flex-end;
    padding-top: 16px;
    border-top: 1px solid #f1f5f9;
}

.prog-footer-between {
    justify-content: space-between !important;
    gap: 10px;
}

/* BENTO GRID — CONSULTAR RELATÓRIOS */
.prog-bento-grid {
    margin-top: 20px;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 14px;
}

.prog-bento-card {
    background: #ffffff;
    border: 1.5px solid #e2e8f0;
    border-radius: 16px;
    padding: 16px 18px;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    gap: 12px;
    transition: transform 0.15s ease, box-shadow 0.16s ease, border-color 0.16s ease;
}

.prog-bento-card:hover {
    transform: translateY(-2px);
    border-color: #10b981;
    box-shadow: 0 10px 24px -8px rgba(16, 185, 129, 0.22);
}

.prog-bento-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
}

.prog-bento-date {
    font-size: 1.05rem;
    font-weight: 800;
    color: #0f172a;
}

.prog-bento-turno {
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.7rem;
    font-weight: 800;
    letter-spacing: 0.03em;
}

.prog-bento-turno.turno-diurno { background: #fef3c7; color: #b45309; }
.prog-bento-turno.turno-noturno { background: #e0e7ff; color: #3730a3; }

.prog-bento-unidade {
    font-size: 0.84rem;
    font-weight: 700;
    color: #334155;
    line-height: 1.3;
}

.prog-bento-metrics {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    padding: 10px 12px;
    border-radius: 12px;
    background: #f8fafc;
    border: 1px solid #f1f5f9;
}

.prog-bento-metrics small {
    display: block;
    font-size: 0.7rem;
    color: #64748b;
    font-weight: 600;
}

.prog-bento-metrics strong {
    display: block;
    font-size: 0.92rem;
    font-weight: 800;
    color: #0f172a;
    margin-top: 2px;
}

.prog-bento-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 0.75rem;
    font-weight: 700;
    color: #059669;
    padding-top: 4px;
    border-top: 1px solid #f1f5f9;
}

/* ==========================================================================
   EFEITO PASTINHA DE ARQUIVO POR DATA — CONSULTAR RELATÓRIOS
   ========================================================================== */

.pastas-datas-stack {
    display: flex;
    flex-direction: column;
    gap: 18px;
    margin-top: 14px;
}

.pasta-data-wrapper {
    position: relative;
    padding-top: 14px; /* Espaço para a aba/orelha da pasta */
}

/* Aba / Orelha superior esquerda da pastinha */
.pasta-data-tab {
    position: absolute;
    top: 0;
    left: 14px;
    height: 26px;
    padding: 0 16px 0 12px;
    background: linear-gradient(180deg, #dbeafe 0%, #bfdbfe 100%);
    border: 1.5px solid #93c5fd;
    border-bottom: none;
    border-radius: 10px 14px 0 0;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 0.72rem;
    font-weight: 800;
    color: #1e3a8a;
    letter-spacing: 0.03em;
    z-index: 2;
    box-shadow: 0 -2px 6px rgba(30, 58, 138, 0.06);
}

.pasta-data-wrapper.is-open .pasta-data-tab {
    background: linear-gradient(180deg, #2563eb 0%, #1d4ed8 100%);
    border-color: #1d4ed8;
    color: #ffffff;
}

/* Corpo principal da pastinha */
.pasta-data-body {
    background: linear-gradient(180deg, #f8fafc 0%, #ffffff 100%);
    border: 1.5px solid #cbd5e1;
    border-radius: 16px;
    box-shadow: 0 8px 20px -10px rgba(15, 23, 42, 0.12), inset 0 1px 0 #ffffff;
    overflow: hidden;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.pasta-data-wrapper.is-open .pasta-data-body {
    border-color: #93c5fd;
    box-shadow: 0 12px 26px -10px rgba(37, 99, 235, 0.16);
}

/* Cabeçalho clicável da pasta */
.pasta-data-header {
    width: 100%;
    border: none;
    background: transparent;
    padding: 16px 18px 14px 18px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    cursor: pointer;
    text-align: left;
    transition: background 0.16s ease;
}

.pasta-data-header:hover {
    background: rgba(239, 246, 255, 0.75);
}

.pasta-header-left {
    display: flex;
    align-items: center;
    gap: 12px;
}

.pasta-folder-icon {
    width: 40px;
    height: 40px;
    border-radius: 11px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1d4ed8;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    transition: all 0.2s ease;
}

.pasta-data-wrapper.is-open .pasta-folder-icon {
    background: #1d4ed8;
    border-color: #1d4ed8;
    color: #ffffff;
}

.pasta-data-titulo {
    font-size: 1rem;
    font-weight: 900;
    color: #0f172a;
    line-height: 1.2;
}

.pasta-data-sub {
    font-size: 0.76rem;
    font-weight: 600;
    color: #64748b;
    margin-top: 2px;
}

.pasta-header-right {
    display: flex;
    align-items: center;
    gap: 10px;
}

.pasta-qtd-pill {
    padding: 4px 11px;
    border-radius: 999px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1e40af;
    font-size: 0.75rem;
    font-weight: 800;
}

.pasta-chevron {
    color: #475569;
    transition: transform 0.22s ease;
}

.pasta-data-wrapper.is-open .pasta-chevron {
    transform: rotate(180deg);
    color: #1d4ed8;
}

/* Conteúdo interno da pasta (grid com os cards daquela data) */
.pasta-data-content {
    padding: 4px 18px 18px 18px;
    border-top: 1px dashed #cbd5e1;
    background: #f8fafc;
}

.pasta-cards-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(270px, 1fr));
    gap: 14px;
    margin-top: 14px;
}
```

### Arquivo: `app/views/css/solicitacoes_he.css`
```css
.sol-he-toolbar {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 18px 22px;
    margin-bottom: 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 14px;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
}

.sol-he-title-wrap {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.sol-he-title-row {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.sol-he-live-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 3px 10px;
    border-radius: 999px;
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    color: #065f46;
    font-size: 0.7rem;
    font-weight: 800;
    letter-spacing: 0.02em;
}

.sol-he-live-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10b981;
}

.sol-he-subtitle {
    font-size: 0.8rem;
    color: #64748b;
}

.sol-he-filters {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
}

.sol-he-check-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    height: 38px;
    padding: 0 14px;
    border-radius: 10px;
    background: #eff6ff;
    border: 1.5px solid #bfdbfe;
    color: #1e3a8a;
    font-size: 0.8rem;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.16s ease;
}

.sol-he-check-pill:hover {
    border-color: #2563eb;
    background: #dbeafe;
}

.sol-he-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(430px, 1fr));
    gap: 16px;
}

@media (max-width: 540px) {
    .sol-he-grid {
        grid-template-columns: 1fr;
    }
}

.sol-he-card {
    background: #ffffff;
    border: 1.5px solid #e2e8f0;
    border-radius: 16px;
    padding: 18px 20px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    box-shadow: 0 4px 14px -4px rgba(15, 23, 42, 0.05);
    transition: border-color 0.18s ease, box-shadow 0.18s ease;
}

.sol-he-card:hover {
    border-color: #93c5fd;
    box-shadow: 0 10px 24px -8px rgba(30, 58, 138, 0.12);
}

.sol-he-card.is-mine {
    border-top: 4px solid #1e3a8a;
}

.sol-he-card-top {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 10px;
}

.sol-he-unit-name {
    font-size: 0.98rem;
    font-weight: 800;
    color: #1e3a8a;
    line-height: 1.25;
}

.sol-he-meta-line {
    font-size: 0.77rem;
    color: #64748b;
    font-weight: 600;
    margin-top: 3px;
}

.sol-he-badges {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
    justify-content: flex-end;
}

.sol-he-qty-pill {
    padding: 4px 10px;
    border-radius: 999px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1e40af;
    font-size: 0.72rem;
    font-weight: 800;
    white-space: nowrap;
}

.sol-he-dest-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 8px 12px;
    font-size: 0.78rem;
    color: #334155;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 6px;
}

.sol-he-mine-tag {
    padding: 2px 8px;
    border-radius: 999px;
    background: #dbeafe;
    color: #1e40af;
    font-size: 0.68rem;
    font-weight: 800;
}

.sol-he-items-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.sol-he-item-row {
    border-radius: 12px;
    padding: 10px 12px;
    border: 1px solid #e2e8f0;
    background: #f8fafc;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
}

.sol-he-item-row.st-APROVADA {
    background: #ecfdf5;
    border-color: #a7f3d0;
}

.sol-he-item-row.st-RECUSADA {
    background: #fef2f2;
    border-color: #fecaca;
}

.sol-he-item-info {
    display: flex;
    flex-direction: column;
    gap: 2px;
    flex: 1;
    min-width: 190px;
}

.sol-he-item-title {
    font-size: 0.81rem;
    font-weight: 700;
    color: #0f172a;
}

.sol-he-item-sub {
    font-size: 0.73rem;
    color: #64748b;
}

.sol-he-item-actions {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    flex-shrink: 0;
}

.sol-he-btn-mini {
    height: 32px;
    padding: 0 12px;
    border-radius: 8px;
    font-size: 0.75rem;
    font-weight: 700;
    border: 1px solid transparent;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 4px;
    transition: all 0.15s ease;
}

.sol-he-btn-mini.aprovar {
    background: #059669;
    color: #ffffff;
}

.sol-he-btn-mini.aprovar:hover {
    background: #047857;
}

.sol-he-btn-mini.recusar {
    background: #ffffff;
    color: #dc2626;
    border-color: #fca5a5;
}

.sol-he-btn-mini.recusar:hover {
    background: #fef2f2;
    border-color: #dc2626;
}

.sol-he-batch-bar {
    padding-top: 10px;
    border-top: 1px dashed #cbd5e1;
    display: flex;
    align-items: center;
    justify-content: flex-end;
    gap: 8px;
    flex-wrap: wrap;
}
```

### Arquivo: `app/views/css/visao_global.css`
```css
/* VISÃO GLOBAL ROOT POR GESTOR */
.gestores-global-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
    gap: 16px;
}
.gestor-global-card {
    background: #ffffff;
    border: 1.5px solid #e2e8f0;
    border-radius: 16px;
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    cursor: pointer;
    transition: all 0.2s ease;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
}
.gestor-global-card:hover {
    transform: translateY(-3px);
    border-color: var(--funfarme-blue);
    box-shadow: 0 12px 24px rgba(30, 58, 138, 0.12);
}
.gestor-global-nome {
    font-size: 0.98rem;
    font-weight: 800;
    color: var(--funfarme-blue);
    line-height: 1.3;
}
.gestor-global-sub {
    font-size: 0.75rem;
    color: var(--text-muted);
    font-weight: 600;
}
.gestor-global-stats {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 2px;
}
.gestor-stat-box {
    border-radius: 10px;
    padding: 10px 12px;
    display: flex;
    flex-direction: column;
    gap: 2px;
}
.gestor-stat-feitas {
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    color: #065f46;
}
.gestor-stat-pend {
    background: #fffbeb;
    border: 1px solid #fde68a;
    color: #92400e;
}
.gestor-stat-num {
    font-size: 1.35rem;
    font-weight: 800;
    line-height: 1.1;
}
.gestor-stat-lbl {
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
}

/* BANNER DO GESTOR SELECIONADO + BARRA DE FERRAMENTAS ORGANIZADA (UX) */
.gestor-detalhe-banner {
    display: none;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-radius: 12px;
    padding: 12px 16px;
    margin-bottom: 14px;
}

.ocorrencias-toolbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 10px 14px;
    margin-bottom: 18px;
}

.toolbar-group-filters {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    flex: 1;
    min-width: 240px;
}

.toolbar-group-filters .input-control {
    min-width: 240px;
    max-width: 340px;
    flex: 1;
}

.toolbar-group-actions {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
}

/* BENTO GRID DE OCORRÊNCIAS */
.bento-ocorrencias-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(235px, 1fr));
    gap: 16px;
}
.bento-person-card {
    background: #ffffff;
    border: 1.5px solid #e2e8f0;
    border-radius: 16px;
    padding: 20px 16px 16px 16px;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 10px;
    cursor: pointer;
    position: relative;
    transition: all 0.22s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
}
.bento-person-card:hover { transform: translateY(-4px); border-color: var(--funfarme-blue); box-shadow: 0 12px 26px rgba(30, 58, 138, 0.12); }

/* DESTAQUE VISUAL NÍTIDO PARA COLABORADOR MOVIMENTADO DE CENTRO DE CUSTO */
.bento-person-card.card-movimentado {
    border: 2px solid #4f46e5;
    border-top: 5px solid #4f46e5;
    background: linear-gradient(180deg, #e0e7ff 0%, #eef2ff 24%, #ffffff 55%);
    box-shadow: 0 6px 18px rgba(79, 70, 229, 0.14);
}
.bento-movimentado-badge {
    width: 100%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 5px;
    padding: 5px 10px;
    border-radius: 8px;
    background: #4f46e5;
    color: #ffffff;
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.3px;
    text-transform: uppercase;
    box-shadow: 0 2px 6px rgba(79, 70, 229, 0.25);
}

.bento-status-dot { position: absolute; top: 13px; right: 13px; width: 10px; height: 10px; border-radius: 50%; }
.dot-pendente { background: #f59e0b; box-shadow: 0 0 0 3px rgba(245, 158, 11, 0.2); }
.dot-analisada { background: #10b981; box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.2); }

.bento-avatar-circle {
    width: 64px;
    height: 64px;
    border-radius: 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: transform 0.2s ease;
}
.bento-person-card:hover .bento-avatar-circle { transform: scale(1.06); }

.avatar-masculino { background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%); color: #1e3a8a; border: 1.5px solid #93c5fd; }
.avatar-feminino { background: linear-gradient(135deg, #fdf2f8 0%, #fce7f3 100%); color: #9d174d; border: 1.5px solid #f472b6; }
.avatar-neutro { background: linear-gradient(135deg, #e2e8f0 0%, #cbd5e1 100%); color: #1e293b; border: 1.5px solid #94a3b8; }
.avatar-analisada { box-shadow: inset 0 0 0 2px rgba(5, 150, 105, 0.45); }

.bento-person-name {
    font-size: 0.9rem;
    font-weight: 800;
    color: var(--text-main);
    line-height: 1.3;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}
.bento-person-role {
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--text-muted);
    line-height: 1.3;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

/* LINHA DO TEMPO */
.bento-timeline {
    width: 100%;
    margin-top: 4px;
    padding: 10px 10px 10px 22px;
    border-radius: 12px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    display: flex;
    flex-direction: column;
    gap: 8px;
    position: relative;
    text-align: left;
}
.bento-timeline::before {
    content: "";
    position: absolute;
    left: 11px;
    top: 15px;
    bottom: 15px;
    width: 2px;
    background: #cbd5e1;
    border-radius: 2px;
}
.timeline-entry {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
    position: relative;
    padding: 5px 8px;
    border-radius: 8px;
    border: 1px solid transparent;
    cursor: pointer;
    transition: all 0.16s ease;
}
.timeline-entry:hover {
    background: #dbeafe;
    border-color: #60a5fa;
    box-shadow: 0 2px 8px rgba(30, 58, 138, 0.14);
    transform: translateX(2px);
}
.timeline-entry:hover .timeline-date { color: #1e3a8a; }
.timeline-entry::before {
    content: "";
    position: absolute;
    left: -14px;
    top: 50%;
    transform: translateY(-50%);
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--funfarme-blue);
    border: 2px solid #ffffff;
    box-shadow: 0 0 0 1px var(--funfarme-blue);
}
.timeline-date { font-size: 0.75rem; font-weight: 800; color: var(--text-main); white-space: nowrap; }
.timeline-icons { display: inline-flex; align-items: center; gap: 4px; }
.tl-icon-badge { width: 22px; height: 22px; border-radius: 7px; display: inline-flex; align-items: center; justify-content: center; border: 1px solid transparent; }
.tl-icon-1 { background: #eff6ff; color: #1d4ed8; border-color: #bfdbfe; }
.tl-icon-2 { background: #fef3c7; color: #b45309; border-color: #fde68a; }
.tl-icon-3 { background: #ecfdf5; color: #059669; border-color: #a7f3d0; }

/* MODAL DETALHES, MOVER CC & DESFAZER */
.detalhe-hero { display: flex; align-items: center; gap: 14px; padding: 14px 16px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 14px; margin-bottom: 16px; }
.detalhe-hero-avatar { width: 52px; height: 52px; border-radius: 16px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.detalhe-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 16px; }
@media (max-width: 520px) { .detalhe-grid { grid-template-columns: 1fr; } }
.detalhe-item { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 10px; padding: 10px 13px; }
.detalhe-item-label { font-size: 0.7rem; font-weight: 700; text-transform: uppercase; color: var(--text-muted); letter-spacing: 0.3px; margin-bottom: 3px; }
.detalhe-item-val { font-size: 0.86rem; font-weight: 700; color: var(--text-main); }
.mover-cc-box { margin-top: 12px; padding: 14px; border-radius: 12px; background: #eff6ff; border: 1.5px solid #93c5fd; display: none; animation: fadeIn 0.2s ease; }
.desfazer-motivo-box { margin-top: 10px; padding: 14px; border-radius: 12px; background: #fef2f2; border: 1.5px solid #fca5a5; display: none; animation: fadeIn 0.18s ease; }

/* MODAL ANÁLISE OPERACIONAL */
.progress-container { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 12px 16px; margin-bottom: 18px; }
.progress-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
.progress-step-label { font-size: 0.8rem; font-weight: 700; color: var(--text-secondary); }
.progress-pct-badge { font-size: 0.85rem; font-weight: 800; color: #059669; background: #d1fae5; border: 1px solid #6ee7b7; padding: 2px 10px; border-radius: 999px; }
.progress-track { width: 100%; height: 12px; background: #e2e8f0; border-radius: 999px; overflow: hidden; }
.progress-fill { height: 100%; width: 25%; background: linear-gradient(90deg, #10b981 0%, #059669 100%); border-radius: 999px; transition: width 0.35s cubic-bezier(0.4, 0, 0.2, 1); }

.single-question-card { background: var(--bg-subtle); border: 1px solid var(--border-color); border-radius: 14px; padding: 20px 18px; }
.single-question-title { font-size: 1rem; font-weight: 700; color: var(--text-main); margin-bottom: 16px; line-height: 1.4; }
.choice-cards-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.choice-card { display: flex; align-items: center; justify-content: center; gap: 8px; padding: 13px 16px; background: #ffffff; border: 2px solid #cbd5e1; border-radius: 12px; font-size: 0.92rem; font-weight: 700; color: var(--text-secondary); cursor: pointer; }
.choice-card:hover { border-color: var(--funfarme-blue); background: #eff6ff; }
.choice-card input[type="radio"] { accent-color: var(--funfarme-blue); width: 17px; height: 17px; cursor: pointer; }
.choice-card:has(input:checked) { border-color: var(--funfarme-blue); background: #eff6ff; color: var(--funfarme-blue); }

.sub-question-block { margin-top: 18px; padding-top: 16px; border-top: 1px dashed #cbd5e1; display: none; animation: fadeIn 0.2s ease; }
.sub-question-title { font-size: 0.92rem; font-weight: 700; color: var(--funfarme-blue); margin-bottom: 12px; }

.redivisao-detalhes-box { margin-top: 16px; padding: 16px; border-radius: 12px; background: #ffffff; border: 1.5px solid #93c5fd; display: none; animation: fadeIn 0.2s ease; }
.redivisao-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
@media (max-width: 520px) { .redivisao-grid { grid-template-columns: 1fr; } }

.cobertura-box { background: #ffffff; border: 1.5px solid #93c5fd; border-radius: 12px; padding: 14px; margin-top: 14px; display: none; animation: fadeIn 0.2s ease; }
.cobertura-label { display: block; font-size: 0.84rem; font-weight: 700; color: var(--funfarme-blue); margin-bottom: 8px; }
.autocomplete-wrap { position: relative; }
.autocomplete-results { position: absolute; top: calc(100% + 4px); left: 0; right: 0; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 10px; box-shadow: 0 12px 28px rgba(15, 23, 42, 0.16); max-height: 220px; overflow-y: auto; z-index: 120; display: none; }
.autocomplete-item { padding: 10px 12px; cursor: pointer; border-bottom: 1px solid #f1f5f9; display: flex; flex-direction: column; gap: 3px; }
.autocomplete-item:last-child { border-bottom: none; }
.autocomplete-item:hover { background: #eff6ff; }
.autocomplete-item strong { font-size: 0.84rem; color: var(--text-main); }
.autocomplete-item span { font-size: 0.75rem; color: var(--text-muted); }

.cobridor-selecionado-card { margin-top: 10px; padding: 10px 12px; border-radius: 10px; background: #eff6ff; border: 1px solid #bfdbfe; display: none; align-items: center; justify-content: space-between; gap: 10px; }
.cobridor-selecionado-info { display: flex; flex-direction: column; gap: 2px; }
.cobridor-selecionado-info strong { font-size: 0.84rem; color: var(--funfarme-blue); }
.cobridor-selecionado-info span { font-size: 0.76rem; color: #334155; font-weight: 600; }
```

### Arquivo: `app/views/html/configuracao_global.html`
```html
<section id="aba-configuracao-global" class="tab-content">
    <style>
        .cg-hub-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 18px;
            margin-top: 16px;
        }

        .cg-hub-card {
            background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
            border: 1.5px solid #e2e8f0;
            border-radius: 18px;
            padding: 22px 20px;
            text-align: left;
            cursor: pointer;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            gap: 14px;
            transition: transform 0.18s ease, box-shadow 0.2s ease, border-color 0.2s ease;
            box-shadow: 0 6px 18px -8px rgba(15, 23, 42, 0.08);
        }

        .cg-hub-card:hover {
            transform: translateY(-3px);
            border-color: #2563eb;
            box-shadow: 0 14px 28px -10px rgba(37, 99, 235, 0.2);
        }

        .cg-hub-icon {
            width: 48px;
            height: 48px;
            border-radius: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .cg-hub-card h3 {
            margin: 0 0 5px 0;
            font-size: 1.02rem;
            font-weight: 800;
            color: #0f172a;
        }

        .cg-hub-card p {
            margin: 0;
            font-size: 0.8rem;
            color: #64748b;
            line-height: 1.45;
        }

        .cg-hub-cta {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            font-size: 0.78rem;
            font-weight: 800;
            color: #1d4ed8;
        }

        .cg-sub-pane {
            display: none;
        }

        .cg-sub-pane.active {
            display: block;
        }

        .cg-panel-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 18px;
            padding: 22px 24px;
            box-shadow: 0 6px 22px -8px rgba(15, 23, 42, 0.07);
        }

        .cg-panel-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
            padding-bottom: 16px;
            margin-bottom: 18px;
            border-bottom: 1px solid #f1f5f9;
        }

        .cg-panel-title-group {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .cg-table-wrap {
            overflow-x: auto;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
        }

        .cg-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 0.84rem;
        }

        .cg-table th {
            background: #f8fafc;
            color: #475569;
            font-size: 0.73rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            padding: 12px 14px;
            text-align: left;
            border-bottom: 1px solid #e2e8f0;
        }

        .cg-table td {
            padding: 12px 14px;
            border-bottom: 1px solid #f1f5f9;
            color: #0f172a;
            vertical-align: middle;
        }

        .cg-table tr:last-child td {
            border-bottom: none;
        }

        .cg-table tr:hover td {
            background: #f8fafc;
        }

        .cg-badge-grupo {
            display: inline-flex;
            align-items: center;
            padding: 4px 10px;
            border-radius: 999px;
            font-size: 0.72rem;
            font-weight: 800;
        }

        .cg-badge-grupo.is-plantao {
            background: #fef3c7;
            color: #b45309;
            border: 1px solid #fcd34d;
        }

        .cg-badge-grupo.is-coord {
            background: #dbeafe;
            color: #1e40af;
            border: 1px solid #93c5fd;
        }

        .cg-badge-vinculo {
            display: inline-flex;
            align-items: center;
            gap: 5px;
            padding: 4px 10px;
            border-radius: 999px;
            font-size: 0.73rem;
            font-weight: 700;
        }

        .cg-badge-vinculo.linked {
            background: #ecfdf5;
            color: #065f46;
            border: 1px solid #a7f3d0;
        }

        .cg-badge-vinculo.unlinked {
            background: #f1f5f9;
            color: #64748b;
            border: 1px solid #cbd5e1;
        }

        .cg-switch-label {
            position: relative;
            display: inline-block;
            width: 44px;
            height: 24px;
        }

        .cg-switch-label input {
            opacity: 0;
            width: 0;
            height: 0;
        }

        .cg-switch-slider {
            position: absolute;
            cursor: pointer;
            inset: 0;
            background-color: #cbd5e1;
            transition: 0.2s;
            border-radius: 999px;
        }

        .cg-switch-slider::before {
            position: absolute;
            content: "";
            height: 18px;
            width: 18px;
            left: 3px;
            bottom: 3px;
            background-color: #ffffff;
            transition: 0.2s;
            border-radius: 50%;
            box-shadow: 0 2px 4px rgba(15, 23, 42, 0.2);
        }

        .cg-switch-label input:checked + .cg-switch-slider {
            background-color: #10b981;
        }

        .cg-switch-label input:checked + .cg-switch-slider::before {
            transform: translateX(20px);
        }

        .cg-kanban-board {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 14px;
            margin-top: 14px;
        }

        .cg-kanban-col {
            background: #f8fafc;
            border: 1.5px solid #cbd5e1;
            border-radius: 14px;
            padding: 12px;
            min-height: 320px;
            display: flex;
            flex-direction: column;
            gap: 8px;
        }

        .cg-kanban-col-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding-bottom: 8px;
            border-bottom: 1px solid #e2e8f0;
            font-size: 0.84rem;
            font-weight: 800;
            color: #0f172a;
        }

        .cg-kanban-dropzone {
            flex: 1;
            display: flex;
            flex-direction: column;
            gap: 7px;
            min-height: 240px;
            padding: 4px;
            border-radius: 10px;
            transition: background 0.15s ease;
        }

        .cg-kanban-dropzone.drag-over {
            background: #dbeafe;
            outline: 2px dashed #2563eb;
        }

        .cg-kanban-item {
            background: #ffffff;
            border: 1px solid #cbd5e1;
            border-radius: 10px;
            padding: 9px 11px;
            font-size: 0.78rem;
            font-weight: 700;
            color: #1e293b;
            cursor: grab;
            box-shadow: 0 2px 5px rgba(15, 23, 42, 0.04);
        }

        .cg-kanban-item:active {
            cursor: grabbing;
        }
    </style>

    <!-- ====================================================================== -->
    <!-- VISÃO HUB: CARDS PRINCIPAIS DA CONFIGURAÇÃO GLOBAL                     -->
    <!-- ====================================================================== -->
    <div id="cg-pane-HUB" class="cg-sub-pane active">
        <div class="cg-panel-card">
            <div class="cg-panel-header" style="margin-bottom: 6px;">
                <div>
                    <h2 class="panel-title" style="margin-bottom: 4px;">Configuração Global do Sistema</h2>
                    <div style="font-size: 0.82rem; color: #64748b;">
                        Gerencie aprovadores de Hora Extra, vinculação de perfis, leitos físicos e agrupamentos do Mapa Assistencial
                    </div>
                </div>
            </div>

            <div class="cg-hub-grid">
                <button type="button" class="cg-hub-card" onclick="alternarSubabaConfigGlobal('COORDENADORES')">
                    <div>
                        <div class="cg-hub-icon" style="background:#eff6ff; color:#1d4ed8;">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                                <circle cx="8.5" cy="7" r="4"></circle>
                                <polyline points="17 11 19 13 23 9"></polyline>
                            </svg>
                        </div>
                        <h3 style="margin-top:14px;">Definir Papéis &amp; Aprovadores</h3>
                        <p>Cadastre responsáveis de GER/COORD/SUP e PLANTÃO ADM e vincule cada nome ao perfil de usuário para receber Solicitações de Hora Extra.</p>
                    </div>
                    <span class="cg-hub-cta">Gerenciar responsáveis →</span>
                </button>

                <button type="button" class="cg-hub-card" onclick="alternarSubabaConfigGlobal('LEITOS')">
                    <div>
                        <div class="cg-hub-icon" style="background:#ecfdf5; color:#059669;">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M2 4v16"></path>
                                <path d="M2 8h18a2 2 0 0 1 2 2v10"></path>
                                <path d="M2 17h20"></path>
                                <path d="M6 8v9"></path>
                            </svg>
                        </div>
                        <h3 style="margin-top:14px;">Calibragem de Leitos</h3>
                        <p>Importe a planilha de leitos físicos e leitos PCP por setor para preenchimento automático na Programação Assistencial.</p>
                    </div>
                    <span class="cg-hub-cta" style="color:#059669;">Configurar leitos →</span>
                </button>

                <button type="button" class="cg-hub-card" onclick="alternarSubabaConfigGlobal('MAPEAMENTO')">
                    <div>
                        <div class="cg-hub-icon" style="background:#fef3c7; color:#b45309;">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                                <rect x="4" y="2" width="16" height="20" rx="2"></rect>
                                <path d="M9 22v-4h6v4"></path>
                                <path d="M8 6h.01"></path>
                                <path d="M16 6h.01"></path>
                                <path d="M12 6h.01"></path>
                            </svg>
                        </div>
                        <h3 style="margin-top:14px;">Mapeamento Centro de Custo</h3>
                        <p>Ative ou oculte unidades assistenciais na fachada do Mapa Assistencial e organize os grupos Kanban (UTI, Enfermaria SUS e COV).</p>
                    </div>
                    <span class="cg-hub-cta" style="color:#b45309;">Mapear unidades →</span>
                </button>

                <button type="button" class="cg-hub-card" onclick="alternarSubabaConfigGlobal('CONDUTAS')">
                    <div>
                        <div class="cg-hub-icon" style="background:#f3e8ff; color:#7e22ce;">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M9 11l3 3L22 4"></path>
                                <path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"></path>
                            </svg>
                        </div>
                        <h3 style="margin-top:14px;">Condutas Assistenciais</h3>
                        <p>Personalize as opções de conduta aplicadas pelo administrador no Registro de Ocorrência do Mapa Assistencial.</p>
                    </div>
                    <span class="cg-hub-cta" style="color:#7e22ce;">Editar catálogo →</span>
                </button>
            </div>
        </div>
    </div>

    <!-- ====================================================================== -->
    <!-- SUB-TELA 1: DEFINIR PAPÉIS (GER/COORD/SUP & PLANTÃO ADM + VÍNCULO)     -->
    <!-- ====================================================================== -->
    <div id="cg-pane-COORDENADORES" class="cg-sub-pane">
        <div class="cg-panel-card">
            <div class="cg-panel-header">
                <div class="cg-panel-title-group">
                    <button type="button" class="btn btn-secondary btn-sm" onclick="alternarSubabaConfigGlobal('HUB')">← Voltar</button>
                    <div>
                        <h2 class="panel-title" style="margin-bottom:2px;">Definir Papéis • GER/COORD/SUP e Plantão Adm</h2>
                        <div style="font-size:0.8rem; color:#64748b;">
                            Vincule cada nome ao respectivo perfil de usuário para que as Solicitações de Hora Extra cheguem diretamente à caixa do aprovador
                        </div>
                    </div>
                </div>

                <div style="display:flex; flex-wrap:wrap; align-items:center; gap:8px;">
                    <select id="cg-filtro-grupo-coord" class="select-control" style="width:175px;" onchange="filtrarTabelaCoordenadoresCG()">
                        <option value="TODOS">Grupo: Todos</option>
                        <option value="COORDENACAO">GER/COORD/SUP</option>
                        <option value="PLANTAO_ADM">PLANTÃO ADM</option>
                    </select>
                    <input
                        type="text"
                        id="cg-busca-coord"
                        class="input-control"
                        style="width:210px;"
                        placeholder="Filtrar nome ou usuário..."
                        oninput="filtrarTabelaCoordenadoresCG()"
                    >
                    <button type="button" class="btn btn-primary" onclick="abrirModalCoordenadorCG()">
                        + Novo Responsável
                    </button>
                </div>
            </div>

            <div class="cg-table-wrap">
                <table class="cg-table">
                    <thead>
                        <tr>
                            <th>Nome na Lista</th>
                            <th>Grupo / Papel</th>
                            <th>Perfil de Usuário Vinculado</th>
                            <th>Atualizado em</th>
                            <th style="text-align:right;">Ações</th>
                        </tr>
                    </thead>
                    <tbody id="tbody-cg-coordenadores">
                        <tr><td colspan="5" style="text-align:center; padding:24px; color:#64748b;">Carregando lista...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <!-- ====================================================================== -->
    <!-- SUB-TELA 2: CALIBRAGEM DE LEITOS                                       -->
    <!-- ====================================================================== -->
    <div id="cg-pane-LEITOS" class="cg-sub-pane">
        <div class="cg-panel-card">
            <div class="cg-panel-header">
                <div class="cg-panel-title-group">
                    <button type="button" class="btn btn-secondary btn-sm" onclick="alternarSubabaConfigGlobal('HUB')">← Voltar</button>
                    <div>
                        <h2 class="panel-title" style="margin-bottom:2px;">Calibragem de Leitos por Setor</h2>
                        <div style="font-size:0.8rem; color:#64748b;">
                            Importe a planilha atualizada de leitos físicos e leitos PCP (.xlsx, .xls ou .csv)
                        </div>
                    </div>
                </div>

                <form id="form-upload-leitos-cg" onsubmit="enviarPlanilhaLeitosCG(event)" style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                    <input type="file" id="inp-arquivo-leitos-cg" accept=".xlsx,.xls,.csv" class="input-control" style="max-width:260px; padding:6px 10px;" required>
                    <button type="submit" id="btn-upload-leitos-cg" class="btn btn-primary">Importar Planilha</button>
                </form>
            </div>

            <div class="cg-table-wrap">
                <table class="cg-table">
                    <thead>
                        <tr>
                            <th>Cód. CC</th>
                            <th>Setor / Unidade</th>
                            <th>Leitos</th>
                            <th>Leitos PCP</th>
                            <th>Total de Leitos</th>
                            <th>Atualizado em</th>
                        </tr>
                    </thead>
                    <tbody id="tbody-cg-leitos">
                        <tr><td colspan="6" style="text-align:center; padding:24px; color:#64748b;">Carregando leitos...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <!-- ====================================================================== -->
    <!-- SUB-TELA 3: MAPEAMENTO CENTRO DE CUSTO & KANBAN                        -->
    <!-- ====================================================================== -->
    <div id="cg-pane-MAPEAMENTO" class="cg-sub-pane">
        <div class="cg-panel-card">
            <div class="cg-panel-header">
                <div class="cg-panel-title-group">
                    <button type="button" class="btn btn-secondary btn-sm" onclick="alternarSubabaConfigGlobal('HUB')">← Voltar</button>
                    <div>
                        <h2 class="panel-title" style="margin-bottom:2px;">Mapeamento de Centros de Custo &amp; Agrupamento Kanban</h2>
                        <div style="font-size:0.8rem; color:#64748b;" id="lbl-resumo-mapeamento-cg">
                            Controle a visibilidade das unidades no Mapa Assistencial e organize os grupos de filtro
                        </div>
                    </div>
                </div>

                <div style="display:flex; gap:8px; flex-wrap:wrap;">
                    <button type="button" class="btn btn-outline btn-sm" onclick="alternarSubabaConfigGlobal('KANBAN')">
                        Organizar Kanban (UTI / Enfermarias)
                    </button>
                    <button type="button" id="btn-salvar-mapeamento-cg" class="btn btn-primary btn-sm" onclick="salvarAlteracoesMapeamentoCG()">
                        Salvar Visibilidade
                    </button>
                </div>
            </div>

            <div id="container-grupos-mapeamento-cg" style="display:flex; flex-direction:column; gap:16px;">
                <div style="text-align:center; padding:28px; color:#64748b;">Carregando mapeamento...</div>
            </div>
        </div>
    </div>

    <!-- ====================================================================== -->
    <!-- SUB-TELA 3B: AGRUPAMENTO KANBAN                                        -->
    <!-- ====================================================================== -->
    <div id="cg-pane-KANBAN" class="cg-sub-pane">
        <div class="cg-panel-card">
            <div class="cg-panel-header">
                <div class="cg-panel-title-group">
                    <button type="button" class="btn btn-secondary btn-sm" onclick="alternarSubabaConfigGlobal('MAPEAMENTO')">← Voltar</button>
                    <div>
                        <h2 class="panel-title" style="margin-bottom:2px;">Agrupamento Kanban do Mapa Assistencial</h2>
                        <div style="font-size:0.8rem; color:#64748b;">
                            Arraste e solte as unidades entre as colunas para definir os grupos de filtro do Mapa Assistencial e Integrado
                        </div>
                    </div>
                </div>

                <button type="button" id="btn-salvar-kanban-cg" class="btn btn-primary" onclick="salvarAgrupamentosKanbanCG()">
                    Salvar Kanban
                </button>
            </div>

            <div id="cg-kanban-board-container" class="cg-kanban-board"></div>
        </div>
    </div>

    <!-- ====================================================================== -->
    <!-- SUB-TELA 4: CATÁLOGO DE CONDUTAS ASSISTENCIAIS                         -->
    <!-- ====================================================================== -->
    <div id="cg-pane-CONDUTAS" class="cg-sub-pane">
        <div class="cg-panel-card">
            <div class="cg-panel-header">
                <div class="cg-panel-title-group">
                    <button type="button" class="btn btn-secondary btn-sm" onclick="alternarSubabaConfigGlobal('HUB')">← Voltar</button>
                    <div>
                        <h2 class="panel-title" style="margin-bottom:2px;">Catálogo de Condutas Assistenciais</h2>
                        <div style="font-size:0.8rem; color:#64748b;">
                            Opções exibidas no modal de Registro de Ocorrência do Mapa Assistencial
                        </div>
                    </div>
                </div>

                <button type="button" class="btn btn-primary" onclick="abrirModalCondutaCG()">
                    + Nova Conduta
                </button>
            </div>

            <div class="cg-table-wrap">
                <table class="cg-table">
                    <thead>
                        <tr>
                            <th>Nome da Conduta</th>
                            <th>Complemento Exigido</th>
                            <th>Atualizado em</th>
                            <th style="text-align:right;">Ações</th>
                        </tr>
                    </thead>
                    <tbody id="tbody-cg-condutas">
                        <tr><td colspan="4" style="text-align:center; padding:24px; color:#64748b;">Carregando condutas...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</section>

<!-- MODAL CADASTRO / EDIÇÃO DE RESPONSÁVEL (DEFINIR PAPÉIS + VÍNCULO DE PERFIL) -->
<div id="modal-cg-coordenador" class="modal-backdrop modal-top">
    <div class="modal-card" style="max-width:500px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3 id="modal-cg-coord-titulo">Novo Responsável</h3>
                <div class="modal-info">Configure o papel e vincule ao perfil de usuário do sistema</div>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalCoordenadorCG()">Fechar</button>
        </div>

        <form onsubmit="salvarCoordenadorCG(event)" class="modal-body-scroll" style="display:flex; flex-direction:column; gap:14px;">
            <input type="hidden" id="cg-coord-id">

            <div class="field-group" style="margin-bottom:0;">
                <label for="cg-coord-nome">Nome do Responsável *</label>
                <input
                    type="text"
                    id="cg-coord-nome"
                    class="input-control"
                    placeholder="Ex: Rafaela Marqui"
                    required
                >
            </div>

            <div class="field-group" style="margin-bottom:0;">
                <label for="cg-coord-grupo">Grupo / Papel *</label>
                <select id="cg-coord-grupo" class="select-control" required>
                    <option value="GER/COORD/SUP">GER/COORD/SUP (Gerência / Coordenação / Supervisão)</option>
                    <option value="PLANTÃO ADM">PLANTÃO ADM (Plantão Administrativo)</option>
                </select>
            </div>

            <div class="field-group" style="margin-bottom:0;">
                <label for="cg-coord-usuario-id">Perfil do Sistema Vinculado (para receber Solicitações de HE)</label>
                <select id="cg-coord-usuario-id" class="select-control">
                    <option value="">Sem vínculo específico (visível a todos os ROOTs)</option>
                </select>
                <small style="display:block; margin-top:5px; font-size:0.74rem; color:#64748b;">
                    Quando um gestor solicitar Hora Extra para este nome, a solicitação aparecerá destacada para o usuário vinculado.
                </small>
            </div>

            <div class="modal-actions" style="margin-top:4px;">
                <button type="button" class="btn btn-secondary" onclick="fecharModalCoordenadorCG()">Cancelar</button>
                <button type="submit" id="btn-salvar-cg-coord" class="btn btn-primary">Salvar Responsável</button>
            </div>
        </form>
    </div>
</div>

<!-- MODAL CADASTRO / EDIÇÃO DE CONDUTA -->
<div id="modal-cg-conduta" class="modal-backdrop modal-top">
    <div class="modal-card" style="max-width:480px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3 id="modal-cg-conduta-titulo">Nova Conduta Assistencial</h3>
                <div class="modal-info">Defina o título e o tipo de campo complementar</div>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalCondutaCG()">Fechar</button>
        </div>

        <form onsubmit="salvarCondutaCG(event)" class="modal-body-scroll" style="display:flex; flex-direction:column; gap:14px;">
            <input type="hidden" id="cg-conduta-id">

            <div class="field-group" style="margin-bottom:0;">
                <label for="cg-conduta-nome">Nome da Conduta *</label>
                <input type="text" id="cg-conduta-nome" class="input-control" placeholder="Ex: Remanejamento interno" required>
            </div>

            <div class="field-group" style="margin-bottom:0;">
                <label for="cg-conduta-complemento">Campo Complementar *</label>
                <select id="cg-conduta-complemento" class="select-control">
                    <option value="NENHUM">Nenhum (apenas seleção)</option>
                    <option value="SETORES_ORIGEM">Lista de Setores de Origem</option>
                    <option value="TEXTO_LIVRE">Campo de Texto Aberto</option>
                </select>
            </div>

            <div class="modal-actions" style="margin-top:4px;">
                <button type="button" class="btn btn-secondary" onclick="fecharModalCondutaCG()">Cancelar</button>
                <button type="submit" id="btn-salvar-cg-conduta" class="btn btn-primary">Salvar Conduta</button>
            </div>
        </form>
    </div>
</div>

<script>
    let cgCoordenadoresCache = [];
    let cgUsuariosSistemaCache = [];
    let cgMapeamentoAlteracoes = new Map();
    let cgKanbanGruposState = [];
    let cgKanbanNaoAgrupadasState = [];

    function inicializarConfiguracaoGlobal() {
        alternarSubabaConfigGlobal("HUB");
    }

    function alternarSubabaConfigGlobal(secao) {
        document.querySelectorAll("#aba-configuracao-global .cg-sub-pane").forEach(p => p.classList.remove("active"));
        const alvo = document.getElementById(`cg-pane-${secao}`) || document.getElementById("cg-pane-HUB");
        if (alvo) alvo.classList.add("active");

        if (secao === "COORDENADORES") carregarCoordenadoresGlobal();
        else if (secao === "LEITOS") carregarLeitosFisicosGlobal();
        else if (secao === "MAPEAMENTO") carregarMapeamentoCCGlobal();
        else if (secao === "KANBAN") carregarKanbanAgrupamentosGlobal();
        else if (secao === "CONDUTAS") carregarCondutasCatalogoGlobal();
    }

    // =========================================================================
    // 1. DEFINIR PAPÉIS (GER/COORD/SUP & PLANTÃO ADM + VÍNCULO USUÁRIO)
    // =========================================================================
    async function carregarCoordenadoresGlobal() {
        const tbody = document.getElementById("tbody-cg-coordenadores");
        if (!tbody) return;
        tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; padding:24px; color:#64748b;">Carregando lista...</td></tr>';

        try {
            const res = await fetch("/api/root/configuracao-global/coordenadores", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                tbody.innerHTML = `<tr><td colspan="5" style="text-align:center; padding:24px; color:#dc2626;">${d.mensagem}</td></tr>`;
                return;
            }
            cgCoordenadoresCache = d.coordenadores || [];
            cgUsuariosSistemaCache = d.usuarios_sistema || [];
            popularSelectUsuariosCoordenadorCG();
            filtrarTabelaCoordenadoresCG();
        } catch (err) {
            tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; padding:24px; color:#dc2626;">Erro ao carregar responsáveis.</td></tr>';
        }
    }

    function popularSelectUsuariosCoordenadorCG(usuarioIdSelecionado = "") {
        const sel = document.getElementById("cg-coord-usuario-id");
        if (!sel) return;
        sel.innerHTML = '<option value="">Sem vínculo específico (visível a todos os ROOTs)</option>' +
            cgUsuariosSistemaCache.map(u => `<option value="${u.id}">${u.label}</option>`).join("");
        if (usuarioIdSelecionado) {
            sel.value = String(usuarioIdSelecionado);
        }
    }

    function filtrarTabelaCoordenadoresCG() {
        const tbody = document.getElementById("tbody-cg-coordenadores");
        if (!tbody) return;

        const grupoFiltro = document.getElementById("cg-filtro-grupo-coord")?.value || "TODOS";
        const termo = (document.getElementById("cg-busca-coord")?.value || "").toLowerCase().trim();

        const filtrados = cgCoordenadoresCache.filter(item => {
            const isPlantao = (item.cargo_funcao || "").toUpperCase().includes("PLANT");
            if (grupoFiltro === "PLANTAO_ADM" && !isPlantao) return false;
            if (grupoFiltro === "COORDENACAO" && isPlantao) return false;
            if (!termo) return true;
            return (
                (item.nome || "").toLowerCase().includes(termo) ||
                (item.cargo_funcao || "").toLowerCase().includes(termo) ||
                (item.usuario_vinculado_nome || "").toLowerCase().includes(termo)
            );
        });

        if (!filtrados.length) {
            tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; padding:24px; color:#64748b;">Nenhum responsável encontrado.</td></tr>';
            return;
        }

        tbody.innerHTML = filtrados.map(item => {
            const isPlantao = (item.cargo_funcao || "").toUpperCase().includes("PLANT");
            const badgeGrupo = isPlantao
                ? '<span class="cg-badge-grupo is-plantao">PLANTÃO ADM</span>'
                : '<span class="cg-badge-grupo is-coord">GER/COORD/SUP</span>';

            const badgeVinculo = item.usuario_vinculado_nome
                ? `<span class="cg-badge-vinculo linked">✓ ${item.usuario_vinculado_nome}</span>`
                : '<span class="cg-badge-vinculo unlinked">Sem perfil vinculado</span>';

            return `
                <tr>
                    <td><strong>${item.nome}</strong></td>
                    <td>${badgeGrupo}</td>
                    <td>${badgeVinculo}</td>
                    <td style="color:#64748b; font-size:0.78rem;">${item.atualizado_em || "--"}</td>
                    <td style="text-align:right; white-space:nowrap;">
                        <button type="button" class="btn btn-outline btn-sm" onclick="abrirModalCoordenadorCG(${item.id})">Editar</button>
                        <button type="button" class="btn btn-danger btn-sm" onclick="excluirCoordenadorCG(${item.id}, '${item.nome.replace(/'/g, "\\'")}')">Excluir</button>
                    </td>
                </tr>
            `;
        }).join("");
    }

    function abrirModalCoordenadorCG(coordId = null) {
        const inpId = document.getElementById("cg-coord-id");
        const inpNome = document.getElementById("cg-coord-nome");
        const selGrupo = document.getElementById("cg-coord-grupo");
        const titulo = document.getElementById("modal-cg-coord-titulo");

        if (coordId) {
            const item = cgCoordenadoresCache.find(c => c.id === coordId);
            if (!item) return;
            inpId.value = item.id;
            inpNome.value = item.nome;
            const isPlantao = (item.cargo_funcao || "").toUpperCase().includes("PLANT");
            selGrupo.value = isPlantao ? "PLANTÃO ADM" : "GER/COORD/SUP";
            popularSelectUsuariosCoordenadorCG(item.usuario_id || "");
            titulo.innerText = "Editar Responsável & Vínculo";
        } else {
            inpId.value = "";
            inpNome.value = "";
            selGrupo.value = "GER/COORD/SUP";
            popularSelectUsuariosCoordenadorCG("");
            titulo.innerText = "Novo Responsável";
        }

        document.getElementById("modal-cg-coordenador").style.display = "flex";
        setTimeout(() => inpNome.focus(), 60);
    }

    function fecharModalCoordenadorCG() {
        document.getElementById("modal-cg-coordenador").style.display = "none";
    }

    async function salvarCoordenadorCG(e) {
        e.preventDefault();
        const id = document.getElementById("cg-coord-id").value;
        const nome = document.getElementById("cg-coord-nome").value.trim();
        const cargo_funcao = document.getElementById("cg-coord-grupo").value;
        const usuario_id = document.getElementById("cg-coord-usuario-id").value || null;

        const btn = document.getElementById("btn-salvar-cg-coord");
        btn.disabled = true;
        btn.innerText = "Salvando...";

        try {
            const url = id
                ? `/api/root/configuracao-global/coordenadores/${id}`
                : "/api/root/configuracao-global/coordenadores";
            const method = id ? "PUT" : "POST";

            const res = await fetch(url, {
                method,
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ nome, cargo_funcao, usuario_id }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                fecharModalCoordenadorCG();
                await carregarCoordenadoresGlobal();
            }
        } catch (err) {
            mostrarToast("Erro ao salvar responsável.", true);
        } finally {
            btn.disabled = false;
            btn.innerText = "Salvar Responsável";
        }
    }

    function excluirCoordenadorCG(coordId, nome) {
        abrirModalConfirmacao({
            titulo: "Excluir Responsável",
            mensagem: `Deseja remover <strong>${nome}</strong> da lista de autorização e solicitação de Hora Extra?`,
            textoBotao: "Excluir",
            onConfirm: async () => {
                try {
                    const res = await fetch(`/api/root/configuracao-global/coordenadores/${coordId}`, { method: "DELETE" });
                    const d = await res.json();
                    mostrarToast(d.mensagem, !d.sucesso);
                    if (d.sucesso) await carregarCoordenadoresGlobal();
                } catch (err) {
                    mostrarToast("Erro ao excluir registro.", true);
                }
            }
        });
    }

    // =========================================================================
    // 2. CALIBRAGEM DE LEITOS
    // =========================================================================
    async function carregarLeitosFisicosGlobal() {
        const tbody = document.getElementById("tbody-cg-leitos");
        if (!tbody) return;
        tbody.innerHTML = '<tr><td colspan="6" style="text-align:center; padding:24px; color:#64748b;">Carregando leitos...</td></tr>';

        try {
            const res = await fetch("/api/root/configuracao-global/leitos", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                tbody.innerHTML = `<tr><td colspan="6" style="text-align:center; padding:24px; color:#dc2626;">${d.mensagem}</td></tr>`;
                return;
            }
            const lista = d.leitos || [];
            if (!lista.length) {
                tbody.innerHTML = '<tr><td colspan="6" style="text-align:center; padding:24px; color:#64748b;">Nenhum leito cadastrado ainda. Importe a planilha acima.</td></tr>';
                return;
            }
            tbody.innerHTML = lista.map(l => `
                <tr>
                    <td><span style="font-family:monospace; font-weight:700;">${l.codigo_cc}</span></td>
                    <td><strong>${l.nome_setor}</strong></td>
                    <td>${l.qtd_leitos}</td>
                    <td>${l.qtd_leitos_pcp}</td>
                    <td><strong style="color:#059669;">${l.total_leitos}</strong></td>
                    <td style="color:#64748b; font-size:0.78rem;">${l.atualizado_em}</td>
                </tr>
            `).join("");
        } catch (err) {
            tbody.innerHTML = '<tr><td colspan="6" style="text-align:center; padding:24px; color:#dc2626;">Erro ao carregar leitos.</td></tr>';
        }
    }

    async function enviarPlanilhaLeitosCG(e) {
        e.preventDefault();
        const inp = document.getElementById("inp-arquivo-leitos-cg");
        if (!inp.files || !inp.files.length) return;

        const formData = new FormData();
        formData.append("arquivo", inp.files[0]);

        const btn = document.getElementById("btn-upload-leitos-cg");
        btn.disabled = true;
        btn.innerText = "Importando...";

        try {
            const res = await fetch("/api/root/configuracao-global/leitos/upload", {
                method: "POST",
                body: formData,
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                inp.value = "";
                await carregarLeitosFisicosGlobal();
            }
        } catch (err) {
            mostrarToast("Erro ao enviar planilha.", true);
        } finally {
            btn.disabled = false;
            btn.innerText = "Importar Planilha";
        }
    }

    // =========================================================================
    // 3. MAPEAMENTO CENTRO DE CUSTO & KANBAN
    // =========================================================================
    async function carregarMapeamentoCCGlobal() {
        const container = document.getElementById("container-grupos-mapeamento-cg");
        if (!container) return;
        cgMapeamentoAlteracoes.clear();
        container.innerHTML = '<div style="text-align:center; padding:28px; color:#64748b;">Carregando mapeamento...</div>';

        try {
            const res = await fetch("/api/root/configuracao-global/mapeamento-cc", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                container.innerHTML = `<div style="text-align:center; padding:24px; color:#dc2626;">${d.mensagem}</div>`;
                return;
            }

            document.getElementById("lbl-resumo-mapeamento-cg").innerText =
                `Total: ${d.total_unidades} unidades • Visíveis no Mapa: ${d.total_ativas} • Ocultas: ${d.total_inativas}`;

            const grupos = d.grupos || [];
            container.innerHTML = grupos.map(g => `
                <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                    <div style="font-size:0.82rem; font-weight:800; color:#1e3a8a; margin-bottom:10px;">
                        ${g.complexo_label} • ${g.andar_label}
                    </div>
                    <div style="display:grid; grid-template-columns:repeat(auto-fill, minmax(280px, 1fr)); gap:10px;">
                        ${(g.unidades || []).map(u => `
                            <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:11px; padding:10px 12px; display:flex; align-items:center; justify-content:space-between; gap:10px;">
                                <div>
                                    <div style="font-size:0.8rem; font-weight:800; color:#0f172a;">${u.nome_unidade}</div>
                                    <div style="font-size:0.72rem; color:#64748b;">${u.bloco_label} • Censo: ${u.qtd_internacao_atual} pac.</div>
                                </div>
                                <label class="cg-switch-label">
                                    <input type="checkbox" ${u.ativo_mapa ? "checked" : ""} onchange="registrarToggleMapeamentoCG('${u.nome_unidade.replace(/'/g, "\\'")}', this.checked)">
                                    <span class="cg-switch-slider"></span>
                                </label>
                            </div>
                        `).join("")}
                    </div>
                </div>
            `).join("");
        } catch (err) {
            container.innerHTML = '<div style="text-align:center; padding:24px; color:#dc2626;">Erro ao carregar mapeamento.</div>';
        }
    }

    function registrarToggleMapeamentoCG(nomeUnidade, ativo) {
        cgMapeamentoAlteracoes.set(nomeUnidade, ativo);
    }

    async function salvarAlteracoesMapeamentoCG() {
        if (!cgMapeamentoAlteracoes.size) {
            mostrarToast("Nenhuma alteração pendente para salvar.");
            return;
        }
        const itens = Array.from(cgMapeamentoAlteracoes.entries()).map(([nome_unidade, ativo_mapa]) => ({
            nome_unidade,
            ativo_mapa,
        }));

        const btn = document.getElementById("btn-salvar-mapeamento-cg");
        btn.disabled = true;
        btn.innerText = "Salvando...";

        try {
            const res = await fetch("/api/root/configuracao-global/mapeamento-cc", {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ itens }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) await carregarMapeamentoCCGlobal();
        } catch (err) {
            mostrarToast("Erro ao salvar visibilidade.", true);
        } finally {
            btn.disabled = false;
            btn.innerText = "Salvar Visibilidade";
        }
    }

    async function carregarKanbanAgrupamentosGlobal() {
        const board = document.getElementById("cg-kanban-board-container");
        if (!board) return;
        board.innerHTML = '<div style="text-align:center; padding:28px; color:#64748b;">Carregando colunas Kanban...</div>';

        try {
            const res = await fetch("/api/mapa-assistencial/agrupamentos", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                board.innerHTML = `<div style="text-align:center; padding:24px; color:#dc2626;">${d.mensagem}</div>`;
                return;
            }
            cgKanbanGruposState = d.grupos || [];
            cgKanbanNaoAgrupadasState = d.nao_agrupadas || [];
            renderizarKanbanBoardCG();
        } catch (err) {
            board.innerHTML = '<div style="text-align:center; padding:24px; color:#dc2626;">Erro ao carregar Kanban.</div>';
        }
    }

    function renderizarKanbanBoardCG() {
        const board = document.getElementById("cg-kanban-board-container");
        if (!board) return;

        const colunas = [
            { codigo: "NAO_AGRUPADAS", label: "Não Agrupadas", unidades: cgKanbanNaoAgrupadasState },
            ...cgKanbanGruposState
        ];

        board.innerHTML = colunas.map(col => `
            <div class="cg-kanban-col">
                <div class="cg-kanban-col-header">
                    <span>${col.label}</span>
                    <span class="pasta-qtd-pill">${(col.unidades || []).length}</span>
                </div>
                <div
                    class="cg-kanban-dropzone"
                    ondragover="event.preventDefault(); this.classList.add('drag-over');"
                    ondragleave="this.classList.remove('drag-over');"
                    ondrop="onDropKanbanCG(event, '${col.codigo}', this)"
                >
                    ${(col.unidades || []).map(un => `
                        <div
                            class="cg-kanban-item"
                            draggable="true"
                            ondragstart="event.dataTransfer.setData('text/plain', '${un.replace(/'/g, "\\'")}')"
                        >
                            ${un}
                        </div>
                    `).join("")}
                </div>
            </div>
        `).join("");
    }

    function onDropKanbanCG(event, destinoCodigo, zoneEl) {
        event.preventDefault();
        zoneEl.classList.remove("drag-over");
        const nomeUn = event.dataTransfer.getData("text/plain");
        if (!nomeUn) return;

        cgKanbanNaoAgrupadasState = cgKanbanNaoAgrupadasState.filter(u => u !== nomeUn);
        cgKanbanGruposState.forEach(g => {
            g.unidades = (g.unidades || []).filter(u => u !== nomeUn);
        });

        if (destinoCodigo === "NAO_AGRUPADAS") {
            cgKanbanNaoAgrupadasState.push(nomeUn);
        } else {
            const alvo = cgKanbanGruposState.find(g => g.codigo === destinoCodigo);
            if (alvo) alvo.unidades.push(nomeUn);
        }
        renderizarKanbanBoardCG();
    }

    async function salvarAgrupamentosKanbanCG() {
        const btn = document.getElementById("btn-salvar-kanban-cg");
        btn.disabled = true;
        btn.innerText = "Salvando...";

        try {
            const res = await fetch("/api/root/configuracao-global/agrupamentos-kanban", {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ grupos: cgKanbanGruposState }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
        } catch (err) {
            mostrarToast("Erro ao salvar Kanban.", true);
        } finally {
            btn.disabled = false;
            btn.innerText = "Salvar Kanban";
        }
    }

    // =========================================================================
    // 4. CATÁLOGO DE CONDUTAS ASSISTENCIAIS
    // =========================================================================
    async function carregarCondutasCatalogoGlobal() {
        const tbody = document.getElementById("tbody-cg-condutas");
        if (!tbody) return;
        tbody.innerHTML = '<tr><td colspan="4" style="text-align:center; padding:24px; color:#64748b;">Carregando condutas...</td></tr>';

        try {
            const res = await fetch("/api/root/configuracao-global/condutas", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                tbody.innerHTML = `<tr><td colspan="4" style="text-align:center; padding:24px; color:#dc2626;">${d.mensagem}</td></tr>`;
                return;
            }
            const lista = d.condutas || [];
            const mapComp = {
                NENHUM: "Nenhum",
                SETORES_ORIGEM: "Seleção de Setores de Origem",
                TEXTO_LIVRE: "Campo de Texto Aberto",
            };
            tbody.innerHTML = lista.map(c => `
                <tr>
                    <td><strong>${c.nome}</strong></td>
                    <td>${mapComp[c.tipo_complemento] || c.tipo_complemento}</td>
                    <td style="color:#64748b; font-size:0.78rem;">${c.atualizado_em || "--"}</td>
                    <td style="text-align:right; white-space:nowrap;">
                        <button type="button" class="btn btn-outline btn-sm" onclick="abrirModalCondutaCG(${c.id}, '${c.nome.replace(/'/g, "\\'")}', '${c.tipo_complemento}')">Editar</button>
                        <button type="button" class="btn btn-danger btn-sm" onclick="excluirCondutaCG(${c.id}, '${c.nome.replace(/'/g, "\\'")}')">Excluir</button>
                    </td>
                </tr>
            `).join("");
        } catch (err) {
            tbody.innerHTML = '<tr><td colspan="4" style="text-align:center; padding:24px; color:#dc2626;">Erro ao carregar condutas.</td></tr>';
        }
    }

    function abrirModalCondutaCG(id = null, nome = "", tipoComplemento = "NENHUM") {
        document.getElementById("cg-conduta-id").value = id || "";
        document.getElementById("cg-conduta-nome").value = nome || "";
        document.getElementById("cg-conduta-complemento").value = tipoComplemento || "NENHUM";
        document.getElementById("modal-cg-conduta-titulo").innerText = id ? "Editar Conduta Assistencial" : "Nova Conduta Assistencial";
        document.getElementById("modal-cg-conduta").style.display = "flex";
    }

    function fecharModalCondutaCG() {
        document.getElementById("modal-cg-conduta").style.display = "none";
    }

    async function salvarCondutaCG(e) {
        e.preventDefault();
        const id = document.getElementById("cg-conduta-id").value;
        const nome = document.getElementById("cg-conduta-nome").value.trim();
        const tipo_complemento = document.getElementById("cg-conduta-complemento").value;

        const btn = document.getElementById("btn-salvar-cg-conduta");
        btn.disabled = true;
        btn.innerText = "Salvando...";

        try {
            const url = id
                ? `/api/root/configuracao-global/condutas/${id}`
                : "/api/root/configuracao-global/condutas";
            const method = id ? "PUT" : "POST";

            const res = await fetch(url, {
                method,
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ nome, tipo_complemento }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                fecharModalCondutaCG();
                await carregarCondutasCatalogoGlobal();
            }
        } catch (err) {
            mostrarToast("Erro ao salvar conduta.", true);
        } finally {
            btn.disabled = false;
            btn.innerText = "Salvar Conduta";
        }
    }

    function excluirCondutaCG(id, nome) {
        abrirModalConfirmacao({
            titulo: "Excluir Conduta",
            mensagem: `Deseja excluir a conduta <strong>${nome}</strong> do catálogo?`,
            textoBotao: "Excluir",
            onConfirm: async () => {
                try {
                    const res = await fetch(`/api/root/configuracao-global/condutas/${id}`, { method: "DELETE" });
                    const d = await res.json();
                    mostrarToast(d.mensagem, !d.sucesso);
                    if (d.sucesso) await carregarCondutasCatalogoGlobal();
                } catch (err) {
                    mostrarToast("Erro ao excluir conduta.", true);
                }
            }
        });
    }
</script>
```

### Arquivo: `app/views/html/convite.html`
```html
<section id="aba-convites" class="tab-content">
    <div class="panel">
        <div class="panel-header">
            <h2 class="panel-title">Novo Convite</h2>
            <button type="button" class="btn btn-outline" onclick="abrirModalHistoricoConvites()">Histórico</button>
        </div>

        <div class="stepper-bar">
            <div class="step-item active" id="step-ind-1"><div class="step-circle">1</div><span class="step-title">Identificação</span></div>
            <div class="step-divider"></div>
            <div class="step-item" id="step-ind-2"><div class="step-circle">2</div><span class="step-title">Centros de Custo</span></div>
            <div class="step-divider"></div>
            <div class="step-item" id="step-ind-3"><div class="step-circle">3</div><span class="step-title">Conferência</span></div>
            <div class="step-divider"></div>
            <div class="step-item" id="step-ind-4"><div class="step-circle">4</div><span class="step-title">Confirmação</span></div>
        </div>

        <div id="step-pane-1" class="step-pane active">
            <div class="form-grid">
                <div class="field-group">
                    <label for="conv-cracha">Crachá *</label>
                    <input type="text" id="conv-cracha" class="input-control" placeholder="Ex: 12345" oninput="ocultarAlertaDuplicado()">
                </div>
                <div class="field-group">
                    <label for="conv-email">E-mail de Envio *</label>
                    <input type="email" id="conv-email" class="input-control" required placeholder="gestor@funfarme.com.br">
                </div>
                <div class="field-group">
                    <label for="conv-validade">Validade</label>
                    <select id="conv-validade" class="select-control">
                        <option value="3">3 dias</option>
                        <option value="7" selected>7 dias</option>
                        <option value="15">15 dias</option>
                    </select>
                </div>
            </div>

            <div id="alerta-convite-duplicado" class="alerta-duplicado-box">
                <span id="lbl-alerta-duplicado">Já existe uma hash disponível para este crachá.</span>
                <button type="button" class="btn btn-danger btn-sm" onclick="abrirModalHistoricoConvites(document.getElementById('conv-cracha').value.trim())">Gerenciar no Histórico</button>
            </div>

            <div class="step-actions" style="justify-content: flex-end;">
                <button type="button" class="btn btn-primary" id="btn-step1-next" onclick="validarEAvancarStep2()">Próximo: Selecionar Setores</button>
            </div>
        </div>

        <div id="step-pane-2" class="step-pane">
            <div class="gestor-pill-banner" id="banner-gestor-validado"><span id="lbl-gestor-validado">--</span></div>
            <div class="field-group">
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom: 6px;">
                    <label>Selecionados: <span id="lbl-qtd-ccs" style="color:var(--funfarme-blue); font-weight:800;">0</span></label>
                    <div style="display:flex; gap:6px; align-items:center;">
                        <input type="text" id="busca-cc" class="input-control" style="padding: 7px 11px; font-size:0.8rem;" placeholder="Buscar setor..." oninput="filtrarCheckboxesCC()">
                        <button type="button" class="btn btn-secondary" style="padding: 7px 12px; font-size:0.78rem;" onclick="alternarTodosCCs(false)">Limpar</button>
                    </div>
                </div>
                <div id="lista-ccs-checkbox" class="cc-checklist"><span style="color:#64748b; font-size:0.8rem;">Carregando setores...</span></div>
            </div>
            <div class="step-actions">
                <button type="button" class="btn btn-secondary" onclick="irParaStep(1)">Voltar</button>
                <button type="button" class="btn btn-primary" onclick="irParaStep(3)">Próximo: Conferir</button>
            </div>
        </div>

        <div id="step-pane-3" class="step-pane">
            <div class="review-card">
                <div class="review-row"><span style="color:var(--text-muted);">Gestor:</span><strong id="rev-gestor" style="color:var(--funfarme-blue);">--</strong></div>
                <div class="review-row"><span style="color:var(--text-muted);">E-mail:</span><strong id="rev-email">--</strong></div>
                <div class="review-row"><span style="color:var(--text-muted);">Validade:</span><strong id="rev-validade">--</strong></div>
                <div class="review-row" style="flex-direction: column;"><span style="color:var(--text-muted);">Setores:</span><div id="rev-ccs-lista" class="review-chips"></div></div>
            </div>
            <div class="step-actions">
                <button type="button" class="btn btn-secondary" id="btn-voltar-step3" onclick="irParaStep(2)">Voltar</button>
                <button type="button" class="btn btn-success" id="btn-gerar-convite" onclick="submeterConviteStepper()">Gerar Hash & Enviar</button>
            </div>
        </div>

        <div id="step-pane-4" class="step-pane">
            <div id="step4-card" class="step4-status-card status-ok">
                <div class="step4-icon" id="step4-icon"></div>
                <h3 class="step4-title" id="step4-titulo">Hash Enviada com Sucesso!</h3>
                <p class="step4-desc" id="step4-descricao">--</p>
                <div class="step4-erro-detalhe" id="step4-erro-box" style="display:none;"></div>
                <div class="step4-hash-box">
                    <span class="codigo-destaque" id="lbl-codigo-hash">--------</span>
                    <button type="button" class="btn btn-primary btn-sm" onclick="copiarCodigo()">Copiar Hash</button>
                </div>
            </div>
            <div class="step-actions" style="justify-content: flex-end;">
                <button type="button" class="btn btn-outline" onclick="abrirModalHistoricoConvites()">Ver Histórico</button>
                <button type="button" class="btn btn-primary" onclick="resetarStepperConvite()">Novo Convite</button>
            </div>
        </div>
    </div>
</section>

<!-- MODAL HISTÓRICO DE CONVITES -->
<div id="modal-historico-convites" class="modal-backdrop">
    <div class="modal-card modal-lg">
        <div class="modal-header">
            <h3>Histórico de Convites</h3>
            <div style="display:flex; gap:8px; align-items:center;">
                <input type="text" id="filtro-hist-convites" class="input-control" style="padding:7px 11px; font-size:0.8rem;" placeholder="Buscar..." oninput="filtrarHistoricoConvites()">
                <button type="button" class="btn btn-secondary" style="padding:7px 12px;" onclick="fecharModalHistoricoConvites()">Fechar</button>
            </div>
        </div>
        <div class="modal-body-scroll table-wrapper">
            <table>
                <thead><tr><th>Crachá</th><th>Gestor</th><th>E-mail</th><th>Setores</th><th>Status</th><th>Expira em</th><th>Ações</th></tr></thead>
                <tbody id="tbody-convites"></tbody>
            </table>
        </div>
    </div>
</div>

<script>
    let listaConvitesCache = [];
    let gestorValidadoAtual = null;

    function ocultarAlertaDuplicado() {
        const box = document.getElementById("alerta-convite-duplicado");
        if (box) box.style.display = "none";
    }

    async function validarEAvancarStep2() {
        const crachaInput = document.getElementById("conv-cracha");
        const emailInput = document.getElementById("conv-email");
        const cracha = crachaInput.value.trim();
        const email = emailInput.value.trim();
        ocultarAlertaDuplicado();
        if (!cracha) { mostrarToast("Informe o crachá do gestor.", true); crachaInput.focus(); return; }
        const btnNext = document.getElementById("btn-step1-next");
        btnNext.disabled = true;
        try {
            const res = await fetch(`/api/colaboradores/${encodeURIComponent(cracha)}`);
            const data = await res.json();
            if (!res.ok || !data.sucesso) {
                gestorValidadoAtual = null;
                if (data.convite_duplicado) {
                    document.getElementById("lbl-alerta-duplicado").innerText = data.mensagem;
                    document.getElementById("alerta-convite-duplicado").style.display = "flex";
                }
                mostrarToast(data.mensagem || "Crachá não encontrado.", true);
                return;
            }
            gestorValidadoAtual = data.colaborador;
            if (!email && gestorValidadoAtual.email) emailInput.value = gestorValidadoAtual.email;
            const emailFinal = emailInput.value.trim();
            if (!emailFinal || !emailFinal.includes("@")) { mostrarToast("Informe um e-mail válido.", true); emailInput.focus(); return; }
            document.getElementById("lbl-gestor-validado").innerText = `${gestorValidadoAtual.cracha} — ${gestorValidadoAtual.nome}`;
            irParaStep(2);
        } catch (e) { mostrarToast("Erro ao validar crachá.", true); }
        finally { btnNext.disabled = false; }
    }

    function irParaStep(numeroStep) {
        if (numeroStep === 3) {
            const selecionados = Array.from(document.querySelectorAll('input[name="ccs_selecionados"]:checked'));
            if (!selecionados.length) { mostrarToast("Selecione ao menos um Centro de Custo.", true); return; }
            document.getElementById("rev-gestor").innerText = gestorValidadoAtual ? `${gestorValidadoAtual.cracha} — ${gestorValidadoAtual.nome}` : document.getElementById("conv-cracha").value.trim();
            document.getElementById("rev-email").innerText = document.getElementById("conv-email").value.trim();
            document.getElementById("rev-validade").innerText = `${document.getElementById("conv-validade").value} dias`;
            document.getElementById("rev-ccs-lista").innerHTML = selecionados.map(cb => `<span class="review-chip">${cb.parentElement.querySelector("span").innerText}</span>`).join("");
        }
        [1, 2, 3, 4].forEach(idx => {
            document.getElementById(`step-pane-${idx}`).classList.toggle("active", idx === numeroStep);
            const ind = document.getElementById(`step-ind-${idx}`);
            ind.classList.remove("active", "completed");
            if (idx < numeroStep) ind.classList.add("completed");
            else if (idx === numeroStep) ind.classList.add(numeroStep === 4 ? "completed" : "active");
        });
    }

    function resetarStepperConvite() {
        gestorValidadoAtual = null;
        ocultarAlertaDuplicado();
        document.getElementById("conv-cracha").value = "";
        document.getElementById("conv-email").value = "";
        document.getElementById("conv-validade").value = "7";
        alternarTodosCCs(false);
        irParaStep(1);
    }

    async function submeterConviteStepper() {
        const cracha = document.getElementById("conv-cracha").value.trim();
        const email_destino = document.getElementById("conv-email").value.trim();
        const dias_validade = parseInt(document.getElementById("conv-validade").value);
        const ccs = Array.from(document.querySelectorAll('input[name="ccs_selecionados"]:checked')).map(el => parseInt(el.value));
        if (!cracha || !email_destino || !ccs.length) { mostrarToast("Verifique os dados.", true); return; }
        const btn = document.getElementById("btn-gerar-convite");
        btn.disabled = true;
        try {
            const res = await fetch("/api/convites", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ cracha, email_destino, dias_validade, centros_custo_ids: ccs }) });
            const data = await res.json();
            if (res.ok && data.sucesso) {
                document.getElementById("lbl-codigo-hash").innerText = data.codigo_ativacao;
                document.getElementById("step4-card").className = `step4-status-card ${data.email_enviado ? "status-ok" : "status-warn"}`;
                document.getElementById("step4-titulo").innerText = data.email_enviado ? "Hash Gerada e Enviada!" : "Hash Gerada (Falha no E-mail)";
                document.getElementById("step4-descricao").innerHTML = `Convite de <strong>${data.colaborador}</strong> para <strong>${email_destino}</strong>.`;
                const erroBox = document.getElementById("step4-erro-box");
                erroBox.style.display = data.email_enviado ? "none" : "block";
                erroBox.innerText = data.erro_envio || "";
                irParaStep(4);
                carregarMetricasRoot();
            } else mostrarToast(data.mensagem || "Erro ao gerar convite.", true);
        } catch (e) { mostrarToast("Erro de comunicação.", true); }
        finally { btn.disabled = false; }
    }

    function atualizarContadorCCs() {
        const lbl = document.getElementById("lbl-qtd-ccs");
        if (lbl) lbl.innerText = document.querySelectorAll('input[name="ccs_selecionados"]:checked').length;
    }

    async function carregarCentrosCusto() {
        const box = document.getElementById("lista-ccs-checkbox");
        if (!box || box.dataset.carregado === "1") return;
        const ccs = await garantirCCsCarregados();
        if (ccs.length) {
            box.dataset.carregado = "1";
            box.innerHTML = ccs.map(cc => `<label class="cc-item" data-texto="${cc.codigo_cc.toLowerCase()} ${cc.nome.toLowerCase()}"><input type="checkbox" name="ccs_selecionados" value="${cc.id}" onchange="atualizarContadorCCs()"><span><strong>${cc.codigo_cc}</strong> - ${cc.nome}</span></label>`).join("");
        }
    }
    function filtrarCheckboxesCC() {
        const t = document.getElementById("busca-cc").value.toLowerCase().trim();
        document.querySelectorAll("#lista-ccs-checkbox .cc-item").forEach(el => el.style.display = el.dataset.texto.includes(t) ? "flex" : "none");
    }
    function alternarTodosCCs(m) {
        document.querySelectorAll('input[name="ccs_selecionados"]').forEach(cb => cb.checked = m);
        atualizarContadorCCs();
    }
    function copiarCodigo() {
        navigator.clipboard.writeText(document.getElementById("lbl-codigo-hash").innerText);
        mostrarToast("Hash copiada!");
    }

    function abrirModalHistoricoConvites(f = "") {
        const inp = document.getElementById("filtro-hist-convites");
        if (inp) inp.value = f;
        document.getElementById("modal-historico-convites").style.display = "flex";
        carregarConvites();
    }
    function fecharModalHistoricoConvites() {
        document.getElementById("modal-historico-convites").style.display = "none";
    }

    async function carregarConvites() {
        const tbody = document.getElementById("tbody-convites");
        if (!tbody) return;
        const res = await fetch("/api/convites");
        const data = await res.json();
        if (data.sucesso) { listaConvitesCache = data.convites; filtrarHistoricoConvites(); }
    }

    function filtrarHistoricoConvites() {
        const termo = document.getElementById("filtro-hist-convites").value.toLowerCase().trim();
        renderizarHistoricoConvites(listaConvitesCache.filter(c => c.cracha.toLowerCase().includes(termo) || c.colaborador.toLowerCase().includes(termo) || c.status.toLowerCase().includes(termo)));
    }

    function renderizarHistoricoConvites(lista) {
        const tbody = document.getElementById("tbody-convites");
        if (!lista.length) { tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;">Nenhum convite encontrado.</td></tr>'; return; }
        tbody.innerHTML = lista.map(c => {
            const pill = c.status === "DISPONIVEL" ? "pill-disponivel" : (c.status === "UTILIZADO" ? "pill-utilizado" : "pill-expirado");
            const acoes = c.status === "DISPONIVEL"
                ? `<div class="acoes-row"><button type="button" class="btn btn-primary btn-sm" onclick="reenviarConvite(${c.id}, this)">Reenviar</button><button type="button" class="btn btn-danger btn-sm" onclick="removerConvite(${c.id}, '${c.cracha}', this)">Remover</button></div>`
                : (c.status === "EXPIRADO" ? `<button type="button" class="btn btn-danger btn-sm" onclick="removerConvite(${c.id}, '${c.cracha}', this)">Remover</button>` : "—");
            return `<tr><td><strong>${c.cracha}</strong></td><td>${c.colaborador}</td><td>${c.email_destino}</td><td>${c.centros_custo.join(", ")}</td><td><span class="status-pill ${pill}">${c.status}</span></td><td>${c.expira_em}</td><td>${acoes}</td></tr>`;
        }).join("");
    }

    async function reenviarConvite(id, btn) {
        btn.disabled = true;
        const res = await fetch(`/api/convites/${id}/reenviar`, { method: "POST" });
        const d = await res.json();
        mostrarToast(d.mensagem, !d.sucesso);
        btn.disabled = false;
        if (d.sucesso) carregarConvites();
    }
    function removerConvite(id, cracha, btn) {
        abrirModalConfirmacao({
            titulo: "Remover Hash", mensagem: `Remover hash do crachá <strong>${cracha}</strong>?`, textoBotao: "Sim, Remover",
            onConfirm: async () => { if (btn) btn.disabled = true; const res = await fetch(`/api/convites/${id}`, { method: "DELETE" }); const d = await res.json(); mostrarToast(d.mensagem, !d.sucesso); if (d.sucesso) { ocultarAlertaDuplicado(); carregarConvites(); carregarMetricasRoot(); } }
        });
    }
</script>
```

### Arquivo: `app/views/html/dashboard_powerbi.html`
```html
<section id="aba-dashboard" class="tab-content">
    <div class="dashboard-pbi-card">
        <div class="dashboard-pbi-header">
            <div class="dashboard-pbi-title-group">
                <h2>Dashboard Executivo — Análise de Hora Extra</h2>
                <p>Indicadores consolidados de ausências, coberturas de hora extra e redimensionamento de equipes.</p>
            </div>

            <div class="dashboard-pbi-actions">
                <button type="button" class="btn-pbi-secondary" onclick="abrirPowerBITelaCheia()">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <polyline points="15 3 21 3 21 9"></polyline>
                        <polyline points="9 21 3 21 3 15"></polyline>
                        <line x1="21" y1="3" x2="14" y2="10"></line>
                        <line x1="3" y1="21" x2="10" y2="14"></line>
                    </svg>
                    <span>Tela Cheia</span>
                </button>

                <button type="button" class="btn-pbi-primary" onclick="abrirPowerBINovaAba()">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                        <polyline points="15 3 21 3 21 9"></polyline>
                        <line x1="10" y1="14" x2="21" y2="3"></line>
                    </svg>
                    <span>Abrir em Nova Aba</span>
                </button>
            </div>
        </div>

        <div class="dashboard-pbi-frame-wrap">
            <iframe
                id="iframe-powerbi-he"
                title="Dashboard Power BI - Análise de Hora Extra"
                src=""
                frameborder="0"
                allowFullScreen="true">
            </iframe>
        </div>
    </div>
</section>

<script>
    let _cacheUrlPowerBI = null;

    async function _obterUrlPowerBISegura() {
        if (_cacheUrlPowerBI) return _cacheUrlPowerBI;

        const resp = await fetch("/api/dashboard/powerbi-url", {
            method: "GET",
            cache: "no-store"
        });
        const data = await resp.json().catch(() => ({}));

        if (!resp.ok || !data.sucesso || !data.url) {
            throw new Error(data.mensagem || "Acesso negado ao Dashboard Power BI.");
        }

        _cacheUrlPowerBI = data.url;
        return _cacheUrlPowerBI;
    }

    async function inicializarAbaDashboard() {
        const iframe = document.getElementById("iframe-powerbi-he");
        if (!iframe || iframe.getAttribute("src")) return;

        try {
            const url = await _obterUrlPowerBISegura();
            iframe.setAttribute("src", url);
        } catch (err) {
            if (typeof mostrarToast === "function") {
                mostrarToast(err.message, true);
            }
        }
    }

    async function abrirPowerBITelaCheia() {
        await inicializarAbaDashboard();
        const iframe = document.getElementById("iframe-powerbi-he");
        if (!iframe) return;

        if (iframe.requestFullscreen) {
            iframe.requestFullscreen();
        } else if (iframe.webkitRequestFullscreen) {
            iframe.webkitRequestFullscreen();
        }
    }

    async function abrirPowerBINovaAba() {
        try {
            const url = await _obterUrlPowerBISegura();
            window.open(url, "_blank", "noopener,noreferrer");
        } catch (err) {
            if (typeof mostrarToast === "function") {
                mostrarToast(err.message, true);
            }
        }
    }
</script>
```

### Arquivo: `app/views/html/gestao_perfis.html`
```html
<section id="aba-gestores" class="tab-content">
    <div class="panel">
        <div class="panel-header">
            <h2 class="panel-title">Gestão de Perfis</h2>
            <div class="filters-row">
                <input type="text" id="filtro-perfis" class="input-control" placeholder="Buscar crachá, nome ou perfil..." oninput="filtrarTabelaPerfis()">
                <button type="button" class="btn btn-primary" onclick="carregarGestores()">Atualizar</button>
            </div>
        </div>
        <div class="table-wrapper">
            <table>
                <thead>
                    <tr>
                        <th style="width: 100px;">Crachá</th>
                        <th>Usuário</th>
                        <th style="width: 110px;">Perfil</th>
                        <th>Centros de Custo</th>
                        <th style="width: 120px;">Status</th>
                        <th style="width: 140px; text-align: right;">Ações</th>
                    </tr>
                </thead>
                <tbody id="tbody-gestores">
                    <tr><td colspan="6" style="text-align:center; color:#64748b;">Carregando perfis...</td></tr>
                </tbody>
            </table>
        </div>
    </div>
</section>

<!-- MODAL EDITAR CENTROS DE CUSTO -->
<div id="modal-editar-cc" class="modal-backdrop">
    <div class="modal-card modal-md">
        <div class="modal-header">
            <div><h3>Editar Centros de Custo</h3><div class="modal-info" id="edit-cc-subtitulo">--</div></div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalEditarCC()">Fechar</button>
        </div>
        <input type="hidden" id="edit-cc-usuario-id">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:10px; flex-wrap:wrap;">
            <span style="font-size:0.82rem; font-weight:700;">Vinculados: <strong id="edit-cc-contador" style="color:var(--funfarme-blue);">0</strong></span>
            <div style="display:flex; gap:6px;">
                <input type="text" id="edit-cc-busca" class="input-control" style="padding:6px 10px; font-size:0.8rem;" placeholder="Buscar setor..." oninput="filtrarCheckboxesEditarCC()">
                <button type="button" class="btn btn-secondary btn-sm" onclick="limparCheckboxesEditarCC()">Limpar</button>
            </div>
        </div>
        <div id="edit-cc-checklist" class="cc-checklist modal-body-scroll"></div>
        <div class="modal-actions" style="justify-content: flex-end;">
            <button type="button" class="btn btn-secondary" onclick="fecharModalEditarCC()">Cancelar</button>
            <button type="button" class="btn btn-success" id="btn-salvar-edit-cc" onclick="salvarEditarCC()">Salvar Setores</button>
        </div>
    </div>
</div>

<!-- MODAL EDITAR PRIVILÉGIOS -->
<div id="modal-editar-privilegios" class="modal-backdrop">
    <div class="modal-card">
        <div class="modal-header"><div><h3>Editar Privilégios</h3><div class="modal-info" id="edit-priv-subtitulo">--</div></div></div>
        <input type="hidden" id="edit-priv-usuario-id">
        <input type="hidden" id="edit-priv-role-selecionado">
        <div class="role-option-grid">
            <div class="role-option-card" id="card-role-GESTOR" onclick="selecionarRoleCard('GESTOR')">
                <div class="role-option-title"><span>GESTOR</span><span class="status-pill pill-gestor-badge">Operacional</span></div>
                <p class="role-option-desc">Visualiza e analisa apenas as ocorrências dos Centros de Custo vinculados.</p>
            </div>
            <div class="role-option-card" id="card-role-ROOT" onclick="selecionarRoleCard('ROOT')">
                <div class="role-option-title"><span>ROOT</span><span class="status-pill pill-utilizado">Admin Total</span></div>
                <p class="role-option-desc">Acesso global a todos os setores, convites, gestão de perfis e cargas ETL.</p>
            </div>
        </div>
        <div class="modal-actions" style="justify-content: flex-end;">
            <button type="button" class="btn btn-secondary" onclick="fecharModalEditarPrivilegios()">Cancelar</button>
            <button type="button" class="btn btn-primary" id="btn-salvar-edit-priv" onclick="salvarEditarPrivilegios()">Salvar Privilégio</button>
        </div>
    </div>
</div>

<!-- MODAL ALTERAR SENHA -->
<div id="modal-editar-senha" class="modal-backdrop">
    <div class="modal-card" style="max-width: 440px;">
        <div class="modal-header"><div><h3>Alterar Senha</h3><div class="modal-info" id="edit-senha-subtitulo">--</div></div></div>
        <form id="form-editar-senha">
            <input type="hidden" id="edit-senha-usuario-id">
            <div class="field-group" style="margin-bottom: 14px;"><label for="edit-nova-senha">Nova Senha *</label><input type="password" id="edit-nova-senha" class="input-control" required minlength="6"></div>
            <div class="field-group"><label for="edit-confirma-senha">Confirmar Nova Senha *</label><input type="password" id="edit-confirma-senha" class="input-control" required minlength="6"></div>
            <div class="modal-actions" style="justify-content: flex-end;">
                <button type="button" class="btn btn-secondary" onclick="fecharModalEditarSenha()">Cancelar</button>
                <button type="submit" class="btn btn-success" id="btn-salvar-edit-senha">Salvar Senha</button>
            </div>
        </form>
    </div>
</div>

<script>
    let listaPerfisCache = [];
    let usuarioLogadoId = null;

    document.addEventListener("click", (e) => {
        if (!e.target.closest(".perfil-action-menu")) fecharTodosMenusPerfil();
    });
    window.addEventListener("scroll", fecharTodosMenusPerfil, true);
    window.addEventListener("resize", fecharTodosMenusPerfil);

    async function carregarGestores() {
        const tbody = document.getElementById("tbody-gestores");
        if (!tbody) return;
        const res = await fetch("/api/gestores");
        const data = await res.json();
        if (data.sucesso) { listaPerfisCache = data.gestores; usuarioLogadoId = data.usuario_logado_id; filtrarTabelaPerfis(); }
    }

    function filtrarTabelaPerfis() {
        const termo = (document.getElementById("filtro-perfis")?.value || "").toLowerCase().trim();
        renderizarTabelaPerfis(listaPerfisCache.filter(g => g.cracha.toLowerCase().includes(termo) || g.nome.toLowerCase().includes(termo) || g.role.toLowerCase().includes(termo) || g.centros_custo.join(" ").toLowerCase().includes(termo)));
    }

    function fecharTodosMenusPerfil() {
        document.querySelectorAll(".perfil-dropdown.open").forEach(el => el.classList.remove("open"));
    }

    function toggleMenuPerfil(event, idUsuario) {
        event.stopPropagation();
        const botao = event.currentTarget;
        const alvo = document.getElementById(`menu-perfil-${idUsuario}`);
        const estavaAberto = alvo.classList.contains("open");
        fecharTodosMenusPerfil();
        if (estavaAberto) return;
        alvo.classList.add("open");
        const rect = botao.getBoundingClientRect();
        const menuWidth = Math.max(alvo.offsetWidth || 215, 215);
        const menuHeight = alvo.offsetHeight || 155;
        let left = Math.min(Math.max(12, rect.right - menuWidth), window.innerWidth - menuWidth - 12);
        let top = rect.bottom + 6;
        if (top + menuHeight > window.innerHeight - 12) top = Math.max(12, rect.top - menuHeight - 6);
        alvo.style.left = `${left}px`;
        alvo.style.top = `${top}px`;
    }

    function renderizarTabelaPerfis(lista) {
        const tbody = document.getElementById("tbody-gestores");
        if (!lista.length) { tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;">Nenhum perfil encontrado.</td></tr>'; return; }
        tbody.innerHTML = lista.map(g => {
            const isRoot = g.role === "ROOT";
            const isSelf = g.id === usuarioLogadoId;
            const itemCC = isRoot ? "" : `<button type="button" class="dropdown-item" onclick="fecharTodosMenusPerfil(); abrirModalEditarCC(${g.id})">Editar Centros de Custo</button>`;
            return `
                <tr>
                    <td><strong>${g.cracha}</strong></td>
                    <td>${g.nome}</td>
                    <td><span class="status-pill ${isRoot ? "pill-utilizado" : "pill-gestor-badge"}">${g.role}</span></td>
                    <td>${isRoot ? '<span style="color:#64748b; font-style:italic;">Acesso Global</span>' : (g.centros_custo.join(", ") || "Nenhum")}</td>
                    <td><span class="status-pill ${g.ativo ? "pill-ativo" : "pill-inativo"}">${g.ativo ? "ATIVO" : "BLOQUEADO"}</span></td>
                    <td style="text-align: right;">
                        <div class="perfil-action-menu">
                            <button type="button" class="btn-gerenciar-perfil" onclick="toggleMenuPerfil(event, ${g.id})"><span>Gerenciar</span> ▾</button>
                            <div id="menu-perfil-${g.id}" class="perfil-dropdown">
                                ${itemCC}
                                <button type="button" class="dropdown-item" onclick="fecharTodosMenusPerfil(); abrirModalEditarPrivilegios(${g.id})" ${isSelf ? "disabled" : ""}>Editar Privilégios</button>
                                <button type="button" class="dropdown-item" onclick="fecharTodosMenusPerfil(); abrirModalEditarSenha(${g.id})">Alterar Senha</button>
                                <div class="dropdown-divider"></div>
                                <button type="button" class="dropdown-item ${g.ativo ? "item-danger" : "item-success"}" onclick="fecharTodosMenusPerfil(); alternarGestor(${g.id})" ${isSelf ? "disabled" : ""}>${g.ativo ? "Bloquear Acesso" : "Ativar Acesso"}</button>
                            </div>
                        </div>
                    </td>
                </tr>
            `;
        }).join("");
    }

    async function abrirModalEditarCC(id) {
        const u = listaPerfisCache.find(x => x.id === id); if (!u || u.role === "ROOT") return;
        document.getElementById("edit-cc-usuario-id").value = u.id;
        document.getElementById("edit-cc-subtitulo").innerText = `${u.cracha} — ${u.nome}`;
        document.getElementById("edit-cc-busca").value = "";
        document.getElementById("modal-editar-cc").style.display = "flex";
        const ccs = await garantirCCsCarregados(); const setV = new Set(u.centros_custo_ids || []);
        document.getElementById("edit-cc-checklist").innerHTML = ccs.map(cc => `<label class="cc-item" data-texto="${cc.codigo_cc.toLowerCase()} ${cc.nome.toLowerCase()}"><input type="checkbox" name="edit_ccs_checks" value="${cc.id}" ${setV.has(cc.id) ? "checked" : ""} onchange="atualizarContadorEditarCC()"><span><strong>${cc.codigo_cc}</strong> - ${cc.nome}</span></label>`).join("");
        atualizarContadorEditarCC();
    }
    function fecharModalEditarCC() { document.getElementById("modal-editar-cc").style.display = "none"; }
    function filtrarCheckboxesEditarCC() { const t = document.getElementById("edit-cc-busca").value.toLowerCase().trim(); document.querySelectorAll("#edit-cc-checklist .cc-item").forEach(el => el.style.display = el.dataset.texto.includes(t) ? "flex" : "none"); }
    function limparCheckboxesEditarCC() { document.querySelectorAll('input[name="edit_ccs_checks"]').forEach(cb => cb.checked = false); atualizarContadorEditarCC(); }
    function atualizarContadorEditarCC() { document.getElementById("edit-cc-contador").innerText = document.querySelectorAll('input[name="edit_ccs_checks"]:checked').length; }
    async function salvarEditarCC() {
        const id = document.getElementById("edit-cc-usuario-id").value;
        const ccsIds = Array.from(document.querySelectorAll('input[name="edit_ccs_checks"]:checked')).map(cb => parseInt(cb.value));
        const res = await fetch(`/api/gestores/${id}/centros-custo`, { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ centros_custo_ids: ccsIds }) });
        const d = await res.json(); mostrarToast(d.mensagem, !d.sucesso); if (d.sucesso) { fecharModalEditarCC(); carregarGestores(); }
    }

    function abrirModalEditarPrivilegios(id) { const u = listaPerfisCache.find(x => x.id === id); if (!u) return; document.getElementById("edit-priv-usuario-id").value = u.id; document.getElementById("edit-priv-subtitulo").innerText = `${u.cracha} — ${u.nome}`; selecionarRoleCard(u.role); document.getElementById("modal-editar-privilegios").style.display = "flex"; }
    function fecharModalEditarPrivilegios() { document.getElementById("modal-editar-privilegios").style.display = "none"; }
    function selecionarRoleCard(r) { document.getElementById("edit-priv-role-selecionado").value = r; document.getElementById("card-role-GESTOR").classList.toggle("selected", r === "GESTOR"); document.getElementById("card-role-ROOT").classList.toggle("selected", r === "ROOT"); }
    async function salvarEditarPrivilegios() { const id = document.getElementById("edit-priv-usuario-id").value; const role = document.getElementById("edit-priv-role-selecionado").value; const res = await fetch(`/api/gestores/${id}/privilegios`, { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ role }) }); const d = await res.json(); mostrarToast(d.mensagem, !d.sucesso); if (d.sucesso) { fecharModalEditarPrivilegios(); carregarGestores(); carregarMetricasRoot(); } }

    function abrirModalEditarSenha(id) { const u = listaPerfisCache.find(x => x.id === id); if (!u) return; document.getElementById("form-editar-senha").reset(); document.getElementById("edit-senha-usuario-id").value = u.id; document.getElementById("edit-senha-subtitulo").innerText = `${u.cracha} — ${u.nome}`; document.getElementById("modal-editar-senha").style.display = "flex"; }
    function fecharModalEditarSenha() { document.getElementById("modal-editar-senha").style.display = "none"; }
    document.getElementById("form-editar-senha")?.addEventListener("submit", async (e) => {
        e.preventDefault();
        const id = document.getElementById("edit-senha-usuario-id").value;
        const nova_senha = document.getElementById("edit-nova-senha").value;
        if (nova_senha !== document.getElementById("edit-confirma-senha").value) { mostrarToast("As senhas não conferem.", true); return; }
        const res = await fetch(`/api/gestores/${id}/senha`, { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ nova_senha }) });
        const d = await res.json(); mostrarToast(d.mensagem, !d.sucesso); if (d.sucesso) fecharModalEditarSenha();
    });

    async function alternarGestor(id) {
        const res = await fetch(`/api/gestores/${id}/alternar-status`, { method: "PUT" });
        const d = await res.json();
        mostrarToast(d.mensagem, !d.sucesso);
        if (d.sucesso) { carregarGestores(); carregarMetricasRoot(); }
    }
</script>
```

### Arquivo: `app/views/html/index.html`
```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Análise de Hora Extra | FUNFARME</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/analise_he.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/visao_global.css') }}">
    {% if perfil == 'GESTOR' %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/programacao_assistencial.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/mapa_assistencial.css') }}">
    {% endif %}
    {% if perfil == 'ROOT' %}
    <link rel="stylesheet" href="{{ url_for('static', filename='css/mapa_assistencial.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/convite.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/gestao_perfis.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/integracao_senior.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/dashboard_powerbi.css') }}">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/solicitacoes_he.css') }}">
    {% endif %}
    <style>
        .kpi-grid-root {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(430px, 1fr));
            gap: 16px;
            margin-bottom: 18px;
        }
        .kpi-grid-gestor {
            display: grid;
            grid-template-columns: 1fr;
            gap: 16px;
            margin-bottom: 18px;
        }
        .nav-badge-count {
            margin-left: auto;
            padding: 2px 8px;
            border-radius: 999px;
            background: #ef4444;
            color: #ffffff;
            font-size: 0.7rem;
            font-weight: 800;
            line-height: 1.2;
            box-shadow: 0 2px 6px rgba(239, 68, 68, 0.35);
        }
    </style>
</head>
<body>

    <div id="sidebar-overlay" class="sidebar-overlay" onclick="toggleSidebarMobile()"></div>

    <aside id="sidebar" class="sidebar">
        <div class="sidebar-top">
            <div class="brand-box">
                <img src="/logo-funfarme" alt="FUNFARME">
                <div class="brand-title">Análise de Hora Extra</div>
            </div>

            <div>
                <div class="nav-section-label">Menu</div>
                <nav class="glass-menu">
                    <button type="button" class="glass-nav-btn active" onclick="trocarAba('aba-faltas', this)">
                        <span class="nav-icon-wrap">
                            {% if perfil == 'ROOT' %}
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1.5"></rect><rect x="14" y="3" width="7" height="7" rx="1.5"></rect><rect x="14" y="14" width="7" height="7" rx="1.5"></rect><rect x="3" y="14" width="7" height="7" rx="1.5"></rect></svg>
                            {% else %}
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                                <circle cx="8.5" cy="7" r="4"></circle>
                                <line x1="18" y1="8" x2="23" y2="13"></line>
                                <line x1="23" y1="8" x2="18" y2="13"></line>
                            </svg>
                            {% endif %}
                        </span>
                        <span>{{ 'Visão Global' if perfil == 'ROOT' else 'Análise de Faltas' }}</span>
                    </button>

                    {% if perfil == 'GESTOR' %}
                    <div class="nav-group-prog">
                        <button type="button" id="btn-menu-prog-pai" class="glass-nav-btn" onclick="toggleSubmenuProgramacao(this)">
                            <span class="nav-icon-wrap">
                                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                    <path d="M9 5H7a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2"></path>
                                    <rect x="9" y="3" width="6" height="4" rx="1"></rect>
                                    <path d="M9 14l2 2 4-4"></path>
                                </svg>
                            </span>
                            <span style="flex:1; text-align:left;">Programação Assistencial</span>
                            <svg id="chevron-prog" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" style="transition: transform 0.2s;">
                                <polyline points="6 9 12 15 18 9"></polyline>
                            </svg>
                        </button>

                        <div id="submenu-programacao" class="glass-submenu" style="display: none; padding-left: 16px; margin-top: 6px; flex-direction: column; gap: 5px;">
                            <button type="button" id="btn-sub-gerar-relatorio" class="glass-nav-btn glass-sub-btn" onclick="abrirGerarRelatorioProgramacao(this)">
                                <span class="nav-icon-wrap" style="width:24px; height:24px;">
                                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4">
                                        <line x1="12" y1="5" x2="12" y2="19"></line>
                                        <line x1="5" y1="12" x2="19" y2="12"></line>
                                    </svg>
                                </span>
                                <span>Gerar Relatório</span>
                            </button>

                            <button type="button" id="btn-sub-consultar-relatorios" class="glass-nav-btn glass-sub-btn" onclick="abrirConsultarRelatoriosProgramacao(this)">
                                <span class="nav-icon-wrap" style="width:24px; height:24px;">
                                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
                                        <circle cx="11" cy="11" r="8"></circle>
                                        <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
                                    </svg>
                                </span>
                                <span>Consultar Relatórios</span>
                            </button>
                        </div>
                    </div>

                    <button type="button" class="glass-nav-btn" onclick="trocarAba('aba-mapa-assistencial', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <rect x="4" y="2" width="16" height="20" rx="2" ry="2"></rect>
                                <path d="M9 22v-4h6v4"></path>
                                <path d="M8 6h.01"></path>
                                <path d="M16 6h.01"></path>
                                <path d="M12 6h.01"></path>
                                <path d="M12 10h.01"></path>
                                <path d="M12 14h.01"></path>
                                <path d="M16 10h.01"></path>
                                <path d="M16 14h.01"></path>
                                <path d="M8 10h.01"></path>
                                <path d="M8 14h.01"></path>
                            </svg>
                        </span>
                        <span>Integrada</span>
                    </button>
                    {% endif %}

                    {% if perfil == 'ROOT' %}
                    <button type="button" class="glass-nav-btn" onclick="trocarAba('aba-mapa-assistencial', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <rect x="4" y="2" width="16" height="20" rx="2" ry="2"></rect>
                                <path d="M9 22v-4h6v4"></path>
                                <path d="M8 6h.01"></path>
                                <path d="M16 6h.01"></path>
                                <path d="M12 6h.01"></path>
                                <path d="M12 10h.01"></path>
                                <path d="M12 14h.01"></path>
                                <path d="M16 10h.01"></path>
                                <path d="M16 14h.01"></path>
                                <path d="M8 10h.01"></path>
                                <path d="M8 14h.01"></path>
                            </svg>
                        </span>
                        <span>Mapa Assistencial</span>
                    </button>

                    <!-- NOVO MENU: SOLICITAÇÕES DE HORA EXTRA (ROOT / COORDENAÇÃO / PLANTÃO ADM) -->
                    <button type="button" id="btn-menu-solicitacoes-he" class="glass-nav-btn" onclick="trocarAba('aba-solicitacoes-he', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <circle cx="12" cy="12" r="10"></circle>
                                <polyline points="12 6 12 12 16 14"></polyline>
                            </svg>
                        </span>
                        <span>Solicitações de HE</span>
                        <span id="badge-nav-sol-he" class="nav-badge-count" style="display:none;">0</span>
                    </button>

                    <button type="button" class="glass-nav-btn" onclick="trocarAba('aba-convites', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.778 7.778 5.5 5.5 0 0 1 7.777-7.777zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4"></path></svg>
                        </span>
                        <span>Convites de Acesso</span>
                    </button>

                    <button type="button" class="glass-nav-btn" onclick="trocarAba('aba-gestores', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg>
                        </span>
                        <span>Gestão de Perfis</span>
                    </button>

                    <button type="button" class="glass-nav-btn" onclick="trocarAba('aba-etl', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><ellipse cx="12" cy="5" rx="9" ry="3"></ellipse><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"></path><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"></path></svg>
                        </span>
                        <span>Integração Senior</span>
                    </button>

                    <button type="button" class="glass-nav-btn" onclick="trocarAba('aba-dashboard', this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"></line><line x1="12" y1="20" x2="12" y2="4"></line><line x1="6" y1="20" x2="6" y2="14"></line></svg>
                        </span>
                        <span>Dashboard</span>
                    </button>

                    <button type="button" id="btn-menu-config-global" class="glass-nav-btn" onclick="abrirHubConfigGlobal(this)">
                        <span class="nav-icon-wrap">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06-.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"></path></svg>
                        </span>
                        <span>Configuração Global</span>
                    </button>
                    {% endif %}
                </nav>
            </div>
        </div>

        <div class="sidebar-footer">
            <div class="user-glass-card" onclick="abrirModalMeuPerfil()" title="Clique para ver seus Centros de Custo e alterar sua senha" style="cursor: pointer; transition: transform 0.15s ease, border-color 0.15s ease;">
                <div style="display:flex; align-items:center; justify-content:space-between; gap:6px;">
                    <div class="user-name">{{ usuario }}</div>
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" style="opacity:0.8; flex-shrink:0;">
                        <circle cx="12" cy="12" r="3"></circle>
                        <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06-.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"></path>
                    </svg>
                </div>
                <div class="user-meta">
                    <span class="user-cracha">Crachá: {{ cracha }}</span>
                    <span class="badge-role {{ 'badge-root' if perfil == 'ROOT' else 'badge-gestor' }}">
                        {{ 'ADMIN' if perfil == 'ROOT' else 'GESTOR' }}
                    </span>
                </div>
                <div id="sidebar-user-ccs-preview" style="margin-top: 8px; padding-top: 7px; border-top: 1px solid rgba(255,255,255,0.12); font-size: 0.7rem; color: #cbd5e1; line-height: 1.35;">
                    Carregando setor...
                </div>
            </div>
            <a href="/logout" class="btn-logout">Sair</a>
        </div>
    </aside>

    <div class="main-wrapper">
        <div class="mobile-topbar">
            <button type="button" class="btn-menu-mobile" onclick="toggleSidebarMobile()">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>
            </button>
            <span style="font-weight:700; font-size:0.95rem;">Análise de Hora Extra</span>
            <span class="badge-role {{ 'badge-root' if perfil == 'ROOT' else 'badge-gestor' }}" onclick="abrirModalMeuPerfil()" style="cursor:pointer;">{{ perfil }}</span>
        </div>

        <main class="container">
            <!-- PAINÉIS DE RESUMO NA VISÃO GLOBAL (SEPARADOS POR DOMÍNIO) -->
            <div id="kpi-grid" class="{{ 'kpi-grid-root' if perfil == 'ROOT' else 'kpi-grid-gestor' }}">

                <!-- BLOCO 1: ANÁLISE DE FALTAS & HORA EXTRA -->
                <section class="premium-kpi-panel" style="margin-bottom: 0; border-top: 4px solid #1e3a8a;">
                    <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:10px;">
                        <div class="premium-kpi-header" style="margin-bottom:0; color:#1e3a8a;">
                            1 • Análise de Faltas &amp; Hora Extra
                        </div>
                        <span style="font-size:0.68rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#eff6ff; color:#1e40af; border:1px solid #bfdbfe; padding:3px 9px; border-radius:999px;">
                            Ponto &amp; Cobertura
                        </span>
                    </div>
                    <div class="premium-kpi-rings">
                        <div class="premium-kpi-ring-card ring-pendente">
                            <span class="premium-kpi-num" id="kpi-pendentes">--</span>
                            <span class="premium-kpi-lbl">Pendentes</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-analisada">
                            <span class="premium-kpi-num" id="kpi-analisadas">--</span>
                            <span class="premium-kpi-lbl">Analisadas</span>
                        </div>
                        {% if perfil == 'ROOT' %}
                        <div class="premium-kpi-ring-card ring-info">
                            <span class="premium-kpi-num" id="kpi-gestores">--</span>
                            <span class="premium-kpi-lbl">Gestores Ativos</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-neutro">
                            <span class="premium-kpi-num" id="kpi-convites">--</span>
                            <span class="premium-kpi-lbl">Convites Ativos</span>
                        </div>
                        {% endif %}
                    </div>
                    <div class="premium-kpi-footer-pill">Controle de Absenteísmo e Hora Extra • FUNFARME</div>
                </section>

                {% if perfil == 'ROOT' %}
                <!-- BLOCO 2: MAPA ASSISTENCIAL & CENSO HOSPITALAR (DOMÍNIO SEPARADO) -->
                <section class="premium-kpi-panel" style="margin-bottom: 0; border-top: 4px solid #059669; background: linear-gradient(180deg, #f0fdf4 0%, #ffffff 36%);">
                    <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:10px;">
                        <div class="premium-kpi-header" style="margin-bottom:0; color:#065f46;">
                            2 • Mapa Assistencial &amp; Censo MV
                        </div>
                        <span style="font-size:0.68rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#ecfdf5; color:#047857; border:1px solid #a7f3d0; padding:3px 9px; border-radius:999px;">
                            Leitos &amp; Dimensionamento
                        </span>
                    </div>
                    <div class="premium-kpi-rings">
                        <div class="premium-kpi-ring-card ring-analisada">
                            <span class="premium-kpi-num" id="vg-mkpi-programadas">--</span>
                            <span class="premium-kpi-lbl">Programadas</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-pendente">
                            <span class="premium-kpi-num" id="vg-mkpi-pendentes">--</span>
                            <span class="premium-kpi-lbl">Pend. Envio</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-info">
                            <span class="premium-kpi-num" id="vg-mkpi-internados">--</span>
                            <span class="premium-kpi-lbl">Internados</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-neutro">
                            <span class="premium-kpi-num" id="vg-mkpi-leitos">--</span>
                            <span class="premium-kpi-lbl">Leitos Op/Vag</span>
                        </div>
                        <div class="premium-kpi-ring-card ring-info">
                            <span class="premium-kpi-num" id="vg-mkpi-colaboradores">--</span>
                            <span class="premium-kpi-lbl">Equipe Efetiva</span>
                        </div>
                    </div>
                    <div class="premium-kpi-footer-pill" id="vg-mkpi-footer" style="background:#ecfdf5; color:#065f46; border:1px solid #a7f3d0;">
                        Dimensionamento Assistencial em Tempo Real • FUNFARME
                    </div>
                </section>
                {% endif %}
            </div>

            <!-- TELA 1: VISÃO GLOBAL / ANÁLISE DE FALTAS -->
            {% include 'visao_global.html' %}

            {% if perfil == 'GESTOR' %}
            <!-- TELA GESTOR: PROGRAMAÇÃO ASSISTENCIAL -->
            {% include 'programacao_assistencial.html' %}

            <!-- TELA GESTOR: INTEGRADO (MAPA ASSISTENCIAL COM RÉGUA DO GESTOR) -->
            {% include 'mapa_assistencial.html' %}
            {% endif %}

            {% if perfil == 'ROOT' %}
            <!-- TELA ROOT: MAPA ASSISTENCIAL (PRÉDIO POR ANDAR E BLOCO) -->
            {% include 'mapa_assistencial.html' %}

            <!-- TELA ROOT: SOLICITAÇÕES DE HORA EXTRA -->
            {% include 'solicitacoes_he.html' %}

            <!-- TELA 2: CONVITES DE ACESSO -->
            {% include 'convite.html' %}

            <!-- TELA 3: GESTÃO DE PERFIS -->
            {% include 'gestao_perfis.html' %}

            <!-- TELA 4: INTEGRAÇÃO SENIOR -->
            {% include 'integracao_senior.html' %}

            <!-- TELA 5: DASHBOARD POWER BI -->
            {% include 'dashboard_powerbi.html' %}

            <!-- TELA 6: CONFIGURAÇÃO GLOBAL -->
            {% include 'configuracao_global.html' %}
            {% endif %}
        </main>
    </div>

    <!-- MODAL MEU PERFIL -->
    <div id="modal-meu-perfil" class="modal-backdrop">
        <div class="modal-card" style="max-width: 500px;" onclick="event.stopPropagation()">
            <div class="modal-header">
                <div>
                    <h3>Meu Perfil e Segurança</h3>
                    <div class="modal-info">{{ usuario }} • Crachá {{ cracha }}</div>
                </div>
                <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalMeuPerfil()">Fechar</button>
            </div>

            <div class="modal-body-scroll">
                <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 12px 14px; margin-bottom: 16px;">
                    <div style="font-size: 0.76rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.03em; color: #475569; margin-bottom: 8px;">
                        {{ 'Acesso Global (Administrador)' if perfil == 'ROOT' else 'Centros de Custo Vinculados ao Meu Perfil' }}
                    </div>
                    <div id="meu-perfil-lista-ccs" style="display: flex; flex-wrap: wrap; gap: 6px;">
                        <span style="font-size:0.82rem; color:#64748b;">Carregando vínculos...</span>
                    </div>
                </div>

                <form id="form-alterar-propria-senha" onsubmit="salvarPropriaSenha(event)" style="display: flex; flex-direction: column; gap: 12px;">
                    <div style="font-size: 0.88rem; font-weight: 800; color: #0f172a; border-bottom: 1px solid #f1f5f9; padding-bottom: 6px;">
                        Alterar Minha Senha
                    </div>

                    <div id="mp-erro-box" style="display:none; padding: 9px 12px; border-radius: 10px; background: #fef2f2; border: 1px solid #fca5a5; color: #b91c1c; font-size: 0.82rem; font-weight: 700;"></div>

                    <div class="field-group" style="margin-bottom: 0;">
                        <label for="mp-cpf">Número do CPF *</label>
                        <input
                            type="text"
                            id="mp-cpf"
                            class="input-control"
                            maxlength="14"
                            placeholder="000.000.000-00"
                            oninput="mascaraCpfPerfil(this)"
                            required
                        >
                    </div>

                    <div class="field-group" style="margin-bottom: 0;">
                        <label for="mp-senha-antiga">Senha Atual (antiga) *</label>
                        <input
                            type="password"
                            id="mp-senha-antiga"
                            class="input-control"
                            placeholder="Digite sua senha atual"
                            required
                        >
                    </div>

                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px;">
                        <div class="field-group" style="margin-bottom: 0;">
                            <label for="mp-nova-senha">Nova Senha *</label>
                            <input
                                type="password"
                                id="mp-nova-senha"
                                class="input-control"
                                minlength="6"
                                placeholder="Mínimo 6 caracteres"
                                required
                            >
                        </div>

                        <div class="field-group" style="margin-bottom: 0;">
                            <label for="mp-confirmar-senha">Confirmar Nova Senha *</label>
                            <input
                                type="password"
                                id="mp-confirmar-senha"
                                class="input-control"
                                minlength="6"
                                placeholder="Repita a nova senha"
                                required
                            >
                        </div>
                    </div>

                    <div class="modal-actions" style="margin-top: 6px;">
                        <button type="button" class="btn btn-secondary" onclick="fecharModalMeuPerfil()">Cancelar</button>
                        <button type="submit" class="btn btn-primary" id="btn-salvar-propria-senha">Salvar Nova Senha</button>
                    </div>
                </form>
            </div>
        </div>
    </div>

    <!-- MODAL DE CONFIRMAÇÃO GLOBAL -->
    <div id="modal-confirmacao" class="modal-backdrop modal-top">
        <div class="modal-card confirm-card">
            <h3 class="confirm-title" id="confirm-titulo">Confirmar</h3>
            <p class="confirm-desc" id="confirm-mensagem">Tem certeza?</p>
            <div class="confirm-actions">
                <button type="button" class="btn btn-secondary" onclick="fecharModalConfirmacao()">Cancelar</button>
                <button type="button" class="btn btn-danger" id="btn-confirmar-acao">Confirmar</button>
            </div>
        </div>
    </div>

    <div id="toast-msg" class="toast"></div>

    <!-- MODAL DE ALERTA DE SEGURANÇA -->
    <div id="modal-sessao-derrubada" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(15, 23, 42, 0.90); backdrop-filter: blur(10px); z-index: 999999; align-items: center; justify-content: center;">
        <div style="background: #1e293b; border: 1px solid #ef4444; border-radius: 16px; padding: 32px 24px; max-width: 430px; width: 92%; text-align: center; box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.6);">
            <div style="background: rgba(239, 68, 68, 0.15); width: 64px; height: 64px; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto 16px auto; border: 1px solid rgba(239, 68, 68, 0.3);">
                <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#ef4444" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path>
                    <line x1="12" y1="9" x2="12" y2="13"></line>
                    <line x1="12" y1="17" x2="12.01" y2="17"></line>
                </svg>
            </div>
            <h3 style="color: #ffffff; font-size: 1.25rem; margin-bottom: 10px; font-weight: 700;" id="titulo-modal-sessao">
                Acesso Simultâneo Detectado
            </h3>
            <p style="color: #cbd5e1; font-size: 0.92rem; line-height: 1.5; margin-bottom: 18px;" id="msg-detalhe-sessao">
                Detectamos um novo login com o seu usuário em outro dispositivo. Por segurança, esta sessão será desconectada.
            </p>
            <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(239, 68, 68, 0.3); border-radius: 10px; padding: 12px; margin-bottom: 20px;">
                <div style="color: #fca5a5; font-size: 0.82rem; font-weight: 600; margin-bottom: 8px;">
                    Desconectando automaticamente em <strong id="contador-segundos" style="font-size: 1rem; color: #ffffff;">30</strong> segundos...
                </div>
                <div style="width: 100%; height: 6px; background: #334155; border-radius: 4px; overflow: hidden;">
                    <div id="barra-progresso-sessao" style="width: 100%; height: 100%; background: #ef4444; transition: width 1s linear;"></div>
                </div>
            </div>
            <button type="button" onclick="redirecionarLoginImediato()" style="width: 100%; padding: 12px; background: #ef4444; color: #ffffff; border: none; border-radius: 8px; font-weight: 700; font-size: 0.95rem; cursor: pointer; transition: background 0.2s;">
                Ir para o Login Agora
            </button>
        </div>
    </div>

    <!-- NÚCLEO JAVASCRIPT COMPARTILHADO -->
    <script>
        let sessaoJaDerrubada = false;
        let intervaloContagem = null;
        let intervaloHeartbeat = null;
        let motivoDesconexaoAtual = "outro_dispositivo";
        let meuPerfilCache = null;

        function redirecionarLoginImediato() {
            clearInterval(intervaloContagem);
            window.location.href = `/login?motivo=${encodeURIComponent(motivoDesconexaoAtual)}`;
        }

        function exibirModalSessao(titulo, mensagem, motivo = "outro_dispositivo") {
            if (sessaoJaDerrubada) return;
            sessaoJaDerrubada = true;
            motivoDesconexaoAtual = motivo;
            clearInterval(intervaloHeartbeat);

            const mainWrapper = document.querySelector(".main-wrapper");
            const sidebar = document.getElementById("sidebar");
            if (mainWrapper) { mainWrapper.style.pointerEvents = "none"; mainWrapper.style.filter = "blur(4px)"; }
            if (sidebar) { sidebar.style.pointerEvents = "none"; sidebar.style.filter = "blur(4px)"; }

            const modal = document.getElementById("modal-sessao-derrubada");
            const elContador = document.getElementById("contador-segundos");
            const elBarra = document.getElementById("barra-progresso-sessao");

            document.getElementById("titulo-modal-sessao").innerText = titulo;
            document.getElementById("msg-detalhe-sessao").innerText = mensagem;
            modal.style.display = "flex";

            let tempoRestante = 30;
            elContador.innerText = tempoRestante;
            elBarra.style.width = "100%";

            intervaloContagem = setInterval(() => {
                tempoRestante--;
                elContador.innerText = tempoRestante;
                elBarra.style.width = Math.max(0, (tempoRestante / 30) * 100) + "%";
                if (tempoRestante <= 0) {
                    clearInterval(intervaloContagem);
                    window.location.href = `/login?motivo=${encodeURIComponent(motivoDesconexaoAtual)}`;
                }
            }, 1000);
        }

        const _fetchOriginal = window.fetch;
        window.fetch = async (...args) => {
            const resp = await _fetchOriginal(...args);
            if (resp.status === 401 && !sessaoJaDerrubada) {
                const data = await resp.clone().json().catch(() => ({}));
                if (data.sessao_expirada) {
                    const ehInatividade = data.motivo === "inatividade";
                    exibirModalSessao(
                        ehInatividade ? "Sessão Expirada por Inatividade" : "Acesso Simultâneo Detectado",
                        data.mensagem || "Detectamos que sua conta foi conectada em outro dispositivo. Esta sessão será desconectada.",
                        data.motivo || "outro_dispositivo"
                    );
                }
            }
            return resp;
        };

        async function checarSessaoAtiva() {
            if (sessaoJaDerrubada) return;
            try { await fetch("/api/verificar-sessao", { method: "GET", cache: "no-store" }); } catch (_) {}
        }
        intervaloHeartbeat = setInterval(checarSessaoAtiva, 25000);

        window.addEventListener("pageshow", (event) => {
            if (event.persisted) {
                checarSessaoAtiva();
            }
        });

        (function () {
            const TEMPO_INATIVIDADE_MS = 30 * 60 * 1000;
            let timerInatividade;
            function resetarTimerInatividade() {
                if (sessaoJaDerrubada) return;
                clearTimeout(timerInatividade);
                timerInatividade = setTimeout(desconectarPorInatividade, TEMPO_INATIVIDADE_MS);
            }
            async function desconectarPorInatividade() {
                if (sessaoJaDerrubada) return;
                try { await _fetchOriginal("/api/logout", { method: "POST" }); } catch (_) {}
                exibirModalSessao(
                    "Sessão Expirada por Inatividade",
                    "Sua sessão ficou inativa por 30 minutos sem atividade no sistema. Por medida de segurança, você será desconectado.",
                    "inatividade"
                );
            }
            ["mousemove", "mousedown", "keypress", "scroll", "touchstart", "click"].forEach(evento => {
                window.addEventListener(evento, resetarTimerInatividade, true);
            });
            resetarTimerInatividade();
        })();

        const PERFIL_LOGADO = "{{ perfil }}";
        let listaCCsGlobal = [];

        function toggleSidebarMobile() {
            document.getElementById("sidebar").classList.toggle("open");
            document.getElementById("sidebar-overlay").classList.toggle("open");
        }

        function mostrarToast(msg, erro = false) {
            const t = document.getElementById("toast-msg");
            t.innerText = msg;
            t.style.background = erro ? "#dc2626" : "#059669";
            t.style.display = "block";
            setTimeout(() => { t.style.display = "none"; }, 5000);
        }

        function exibirErroMeuPerfil(msg) {
            const box = document.getElementById("mp-erro-box");
            if (!box) return;
            if (!msg) {
                box.style.display = "none";
                box.innerText = "";
                return;
            }
            box.innerText = msg;
            box.style.display = "block";
        }

        function mascaraCpfPerfil(input) {
            let v = input.value.replace(/\D/g, "").slice(0, 11);
            v = v.replace(/(\d{3})(\d)/, "$1.$2");
            v = v.replace(/(\d{3})(\d)/, "$1.$2");
            v = v.replace(/(\d{3})(\d{1,2})$/, "$1-$2");
            input.value = v;
        }

        async function carregarDadosMeuPerfil() {
            try {
                const res = await fetch("/api/meu-perfil", { cache: "no-store" });
                const d = await res.json();
                if (!d.sucesso || !d.perfil) return null;
                meuPerfilCache = d.perfil;

                const sidebarPreview = document.getElementById("sidebar-user-ccs-preview");
                const bannerGestorCCs = document.getElementById("lbl-gestor-ccs-vinculados");

                if (d.perfil.role === "ROOT") {
                    if (sidebarPreview) {
                        sidebarPreview.innerHTML = "<span>Setor: <strong>Todos (Visão Global)</strong></span>";
                    }
                } else if (d.perfil.centros_custo && d.perfil.centros_custo.length) {
                    const primeiro = d.perfil.centros_custo[0].label;
                    const extras = d.perfil.centros_custo.length - 1;
                    if (sidebarPreview) {
                        sidebarPreview.innerHTML = extras > 0
                            ? `<span>CC: <strong>${primeiro}</strong> (+${extras})</span>`
                            : `<span>CC: <strong>${primeiro}</strong></span>`;
                    }
                    if (bannerGestorCCs) {
                        bannerGestorCCs.innerText = d.perfil.centros_custo.map(c => c.label).join(" • ");
                    }
                } else {
                    if (sidebarPreview) {
                        sidebarPreview.innerHTML = "<span>Nenhum CC vinculado</span>";
                    }
                    if (bannerGestorCCs) {
                        bannerGestorCCs.innerText = "Nenhum Centro de Custo vinculado";
                    }
                }

                return d.perfil;
            } catch (e) {
                return null;
            }
        }

        async function abrirModalMeuPerfil() {
            document.getElementById("form-alterar-propria-senha").reset();
            exibirErroMeuPerfil("");
            const modal = document.getElementById("modal-meu-perfil");
            const containerCCs = document.getElementById("meu-perfil-lista-ccs");
            containerCCs.innerHTML = '<span style="font-size:0.82rem; color:#64748b;">Carregando vínculos...</span>';
            modal.style.display = "flex";

            const perfilData = await carregarDadosMeuPerfil();
            if (!perfilData) {
                containerCCs.innerHTML = '<span style="font-size:0.82rem; color:#dc2626;">Não foi possível carregar os Centros de Custo.</span>';
                return;
            }

            if (perfilData.role === "ROOT") {
                containerCCs.innerHTML = '<span class="status-pill pill-analisada">Administrador ROOT • Acesso a todos os Centros de Custo</span>';
            } else if (perfilData.centros_custo && perfilData.centros_custo.length) {
                containerCCs.innerHTML = perfilData.centros_custo.map(cc => `
                    <span style="display:inline-flex; align-items:center; padding:5px 10px; border-radius:999px; background:#eff6ff; border:1px solid #bfdbfe; color:#1e40af; font-size:0.76rem; font-weight:700;">
                        ${cc.label}
                    </span>
                `).join("");
            } else {
                containerCCs.innerHTML = '<span style="font-size:0.82rem; color:#64748b;">Nenhum Centro de Custo vinculado.</span>';
            }
        }

        function fecharModalMeuPerfil() {
            exibirErroMeuPerfil("");
            document.getElementById("modal-meu-perfil").style.display = "none";
        }

        async function salvarPropriaSenha(e) {
            e.preventDefault();
            exibirErroMeuPerfil("");

            const cpf = document.getElementById("mp-cpf").value.trim();
            const senhaAntiga = document.getElementById("mp-senha-antiga").value.trim();
            const novaSenha = document.getElementById("mp-nova-senha").value.trim();
            const confirmarSenha = document.getElementById("mp-confirmar-senha").value.trim();

            if (novaSenha !== confirmarSenha) {
                exibirErroMeuPerfil("Senha não combina");
                mostrarToast("Senha não combina", true);
                return;
            }

            if (novaSenha.length < 6) {
                exibirErroMeuPerfil("A nova senha deve ter no mínimo 6 caracteres.");
                mostrarToast("A nova senha deve ter no mínimo 6 caracteres.", true);
                return;
            }

            const btn = document.getElementById("btn-salvar-propria-senha");
            btn.disabled = true;
            btn.innerText = "Salvando...";

            try {
                const res = await fetch("/api/meu-perfil/alterar-senha", {
                    method: "PUT",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({
                        cpf,
                        senha_antiga: senhaAntiga,
                        nova_senha: novaSenha,
                        confirmar_senha: confirmarSenha,
                    }),
                });
                const d = await res.json();
                if (!d.sucesso) {
                    const msgErro = d.mensagem || "Erro ao alterar senha.";
                    exibirErroMeuPerfil(msgErro);
                    mostrarToast(msgErro, true);
                    return;
                }

                mostrarToast(d.mensagem || "Senha alterada com sucesso!");
                fecharModalMeuPerfil();
            } catch (err) {
                exibirErroMeuPerfil("Erro ao alterar senha.");
                mostrarToast("Erro ao alterar senha.", true);
            } finally {
                btn.disabled = false;
                btn.innerText = "Salvar Nova Senha";
            }
        }

        function fecharSubmenuProgramacao() {
            const submenu = document.getElementById("submenu-programacao");
            const chevron = document.getElementById("chevron-prog");
            if (submenu) submenu.style.display = "none";
            if (chevron) chevron.style.transform = "rotate(0deg)";
        }

        function trocarAba(idAba, btn) {
            if (typeof fecharTodosMenusPerfil === "function") fecharTodosMenusPerfil();
            if (idAba !== "aba-programacao") fecharSubmenuProgramacao();

            document.querySelectorAll(".tab-content").forEach(el => el.classList.remove("active"));
            document.querySelectorAll(".glass-nav-btn").forEach(el => el.classList.remove("active"));
            document.getElementById(idAba).classList.add("active");
            if (btn) btn.classList.add("active");

            const kpiGrid = document.getElementById("kpi-grid");
            if (kpiGrid) kpiGrid.style.display = (idAba === "aba-faltas") ? "grid" : "none";

            if (window.innerWidth <= 920) {
                document.getElementById("sidebar").classList.remove("open");
                document.getElementById("sidebar-overlay").classList.remove("open");
            }

            if (idAba === "aba-faltas") {
                if (typeof carregarFaltas === "function") carregarFaltas();
                carregarMetricasRoot();
            }
            else if (idAba === "aba-mapa-assistencial" && typeof carregarMapaAssistencial === "function") carregarMapaAssistencial();
            else if (idAba === "aba-solicitacoes-he" && typeof carregarSolicitacoesHoraExtraRoot === "function") carregarSolicitacoesHoraExtraRoot();
            else if (idAba === "aba-convites" && typeof carregarCentrosCusto === "function") carregarCentrosCusto();
            else if (idAba === "aba-gestores" && typeof carregarGestores === "function") carregarGestores();
            else if (idAba === "aba-etl" && typeof iniciarMonitoramentoETL === "function") iniciarMonitoramentoETL();
            else if (idAba === "aba-dashboard" && typeof inicializarAbaDashboard === "function") inicializarAbaDashboard();
            else if (idAba === "aba-configuracao-global" && typeof inicializarConfiguracaoGlobal === "function") inicializarConfiguracaoGlobal();
        }

        function abrirHubConfigGlobal(btn) {
            trocarAba("aba-configuracao-global", btn);
        }

        function toggleSubmenuProgramacao(btnPai) {
            const submenu = document.getElementById("submenu-programacao");
            const chevron = document.getElementById("chevron-prog");
            if (!submenu) return;

            const abrindo = submenu.style.display === "none" || submenu.style.display === "";
            submenu.style.display = abrindo ? "flex" : "none";
            if (chevron) chevron.style.transform = abrindo ? "rotate(180deg)" : "rotate(0deg)";
        }

        function abrirGerarRelatorioProgramacao(btnSub) {
            trocarAba("aba-programacao", btnSub);
            const btnPai = document.getElementById("btn-menu-prog-pai");
            if (btnPai) btnPai.classList.add("active");
            if (typeof alternarVisaoProgramacao === "function") {
                alternarVisaoProgramacao("GERAR");
            }
        }

        function abrirConsultarRelatoriosProgramacao(btnSub) {
            trocarAba("aba-programacao", btnSub);
            const btnPai = document.getElementById("btn-menu-prog-pai");
            if (btnPai) btnPai.classList.add("active");
            if (typeof alternarVisaoProgramacao === "function") {
                alternarVisaoProgramacao("CONSULTAR");
            }
        }

        function abrirModalConfirmacao({ titulo, mensagem, textoBotao = "Confirmar", onConfirm }) {
            const modal = document.getElementById("modal-confirmacao");
            const btnConfirmar = document.getElementById("btn-confirmar-acao");
            document.getElementById("confirm-titulo").innerText = titulo;
            document.getElementById("confirm-mensagem").innerHTML = mensagem;
            btnConfirmar.innerText = textoBotao;
            btnConfirmar.disabled = false;
            btnConfirmar.onclick = async () => {
                btnConfirmar.disabled = true;
                btnConfirmar.innerText = "Processando...";
                await onConfirm();
                fecharModalConfirmacao();
            };
            modal.style.display = "flex";
        }

        function fecharModalConfirmacao() {
            document.getElementById("modal-confirmacao").style.display = "none";
        }

        async function garantirCCsCarregados() {
            if (listaCCsGlobal.length > 0) return listaCCsGlobal;
            try {
                const res = await fetch("/api/centros-custo");
                if (res.ok) {
                    const d = await res.json();
                    if (d.sucesso && d.centros_custo) {
                        listaCCsGlobal = d.centros_custo;
                        return listaCCsGlobal;
                    }
                }
                const resT = await fetch("/api/centros-custo/transferencia");
                if (resT.ok) {
                    const dT = await resT.json();
                    listaCCsGlobal = dT.todos_centros_custo || dT.centros_custo || [];
                }
            } catch (e) {}
            return listaCCsGlobal;
        }

        function atualizarCardsAssistenciaisVisaoGlobal(dadosMapa) {
            if (!dadosMapa || !dadosMapa.resumo) return;
            const r = dadosMapa.resumo;
            const elProg = document.getElementById("vg-mkpi-programadas");
            if (elProg) elProg.innerText = `${r.unidades_programadas}/${r.total_unidades}`;
            const elPend = document.getElementById("vg-mkpi-pendentes");
            if (elPend) elPend.innerText = r.unidades_pendentes;
            const elInt = document.getElementById("vg-mkpi-internados");
            if (elInt) elInt.innerText = r.total_internados;
            const elLeit = document.getElementById("vg-mkpi-leitos");
            if (elLeit) elLeit.innerText = `${r.total_leitos_operacionais}/${r.total_leitos_vagos}`;
            const elCol = document.getElementById("vg-mkpi-colaboradores");
            if (elCol) elCol.innerText = r.total_colab_efetivos;
            const elFoot = document.getElementById("vg-mkpi-footer");
            if (elFoot) {
                elFoot.innerText = `Ref.: ${dadosMapa.data_br} (${dadosMapa.turno})` +
                    (r.censo_atualizado_em ? ` • Censo MV: ${r.censo_atualizado_em}` : "");
            }
        }

        function atualizarBadgeNavSolicitacoesHE(qtdPendentes) {
            const badge = document.getElementById("badge-nav-sol-he");
            if (!badge) return;
            const total = Number(qtdPendentes || 0);
            if (total > 0) {
                badge.innerText = total;
                badge.style.display = "inline-block";
            } else {
                badge.style.display = "none";
            }
        }

        async function carregarMetricasRoot() {
            if (PERFIL_LOGADO !== "ROOT") return;
            try {
                const [resFaltas, resMapa] = await Promise.all([
                    fetch("/api/dashboard/metricas", { cache: "no-store" }),
                    fetch("/api/root/mapa-assistencial", { cache: "no-store" })
                ]);
                const dF = await resFaltas.json();
                if (dF.sucesso) {
                    document.getElementById("kpi-pendentes").innerText = dF.kpis.pendentes;
                    document.getElementById("kpi-analisadas").innerText = dF.kpis.analisadas;
                    document.getElementById("kpi-gestores").innerText = dF.kpis.gestores_ativos;
                    document.getElementById("kpi-convites").innerText = dF.kpis.convites_disponiveis;
                    atualizarBadgeNavSolicitacoesHE(dF.kpis.solicitacoes_he_pendentes);
                }
                const dM = await resMapa.json();
                if (dM.sucesso) {
                    atualizarCardsAssistenciaisVisaoGlobal(dM);
                }
            } catch (_) {}
        }

        document.addEventListener("DOMContentLoaded", () => {
            carregarDadosMeuPerfil();
            carregarMetricasRoot();
            if (typeof carregarFaltas === "function") carregarFaltas();
        });
    </script>
</body>
</html>
```

### Arquivo: `app/views/html/integracao_senior.html`
```html
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/theme/material-darker.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/hint/show-hint.min.css">

<section id="aba-etl" class="tab-content">
    <div class="panel etl-panel-full">
        <!-- CABEÇALHO + SUB-NAVEGAÇÃO -->
        <div class="etl-topbar">
            <div class="etl-topbar-left">
                <h2 class="panel-title">Integração Senior &amp; Censo MV</h2>
                <span class="etl-recovery-pill" title="Persistido em agendamentos_config.json">
                    <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                        <polyline points="9 12 11 14 15 10"></polyline>
                    </svg>
                    <span>Auto-Recovery</span>
                </span>
            </div>

            <div class="etl-subnav" role="tablist">
                <button type="button" class="etl-subtab active" onclick="trocarSubAbaETL('sub-cargas', this)">
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon>
                    </svg>
                    <span>Cargas &amp; Terminal</span>
                </button>

                <button type="button" class="etl-subtab" onclick="trocarSubAbaETL('sub-sql', this)">
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <ellipse cx="12" cy="5" rx="9" ry="3"></ellipse>
                        <path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"></path>
                        <path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"></path>
                    </svg>
                    <span>Console SQL</span>
                </button>
            </div>
        </div>

        <!-- TELA 1: CARDS DE CARGA + TERMINAL AO VIVO -->
        <div id="sub-cargas" class="etl-subview active">
            <div class="etl-grid">
                <!-- CARD 1: FALTAS -->
                <div class="etl-card">
                    <div class="etl-card-header">
                        <div class="etl-card-title-wrap">
                            <div class="etl-card-icon icon-blue">
                                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                    <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
                                    <line x1="16" y1="2" x2="16" y2="6"></line>
                                    <line x1="8" y1="2" x2="8" y2="6"></line>
                                    <line x1="3" y1="10" x2="21" y2="10"></line>
                                </svg>
                            </div>
                            <div>
                                <h4>Ocorrências (D-15)</h4>
                                <span class="etl-card-sub">Sincronização de faltas</span>
                            </div>
                        </div>
                        <span id="badge-sched-faltas" class="sched-badge sched-off">MANUAL</span>
                    </div>

                    <div class="sched-box">
                        <div class="sched-controls">
                            <div class="input-unit-wrap">
                                <input
                                    type="number"
                                    id="intervalo-faltas"
                                    class="sched-input"
                                    value="2"
                                    min="0.1"
                                    step="0.1"
                                    placeholder="Ex: 2"
                                >
                                <span class="input-unit-suffix">horas</span>
                            </div>
                            <button type="button" id="btn-sched-faltas" class="btn-etl-sched btn-sched-activate" onclick="alternarAgendamento('faltas')">
                                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                    <circle cx="12" cy="12" r="10"></circle>
                                    <polyline points="12 6 12 12 16 14"></polyline>
                                </svg>
                                <span>Agendar</span>
                            </button>
                        </div>

                        <div id="clock-panel-faltas" class="sched-clock-clean" style="display:none;">
                            <div class="sched-clock-clean-top">
                                <span class="sched-clock-clean-label">
                                    <span id="clock-pulse-faltas" class="clock-live-dot"></span>
                                    <span id="clock-label-faltas">PRÓXIMA EXECUÇÃO EM</span>
                                </span>
                                <span id="pct-rem-faltas" class="sched-rem-pill">Faltam 100%</span>
                            </div>
                            <div id="clock-digits-faltas" class="sched-clock-digits-clean">00:00:00</div>
                            <div class="sched-progress-track">
                                <div id="progress-bar-faltas" class="sched-progress-fill fill-blue" style="width: 0%;"></div>
                            </div>
                            <div id="pct-text-faltas" class="sched-pct-sub">Progresso: 0%</div>
                        </div>

                        <div id="info-sched-faltas" class="sched-meta">Execução manual</div>
                    </div>

                    <div class="etl-card-footer">
                        <button type="button" class="btn-etl-run btn-run-primary" onclick="dispararETL('faltas', this)">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                <polygon points="5 3 19 12 5 21 5 3"></polygon>
                            </svg>
                            <span>Executar Agora</span>
                        </button>
                    </div>
                </div>

                <!-- CARD 2: ESTRUTURA -->
                <div class="etl-card">
                    <div class="etl-card-header">
                        <div class="etl-card-title-wrap">
                            <div class="etl-card-icon icon-amber">
                                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                    <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                                    <circle cx="9" cy="7" r="4"></circle>
                                    <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                                    <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
                                </svg>
                            </div>
                            <div>
                                <h4>Estrutura &amp; Colaboradores</h4>
                                <span class="etl-card-sub">Setores, cargos e ativos</span>
                            </div>
                        </div>
                        <span id="badge-sched-estrutura" class="sched-badge sched-off">MANUAL</span>
                    </div>

                    <div class="sched-box">
                        <div class="sched-controls">
                            <div class="input-unit-wrap">
                                <input
                                    type="number"
                                    id="intervalo-estrutura"
                                    class="sched-input"
                                    value="24"
                                    min="0.1"
                                    step="0.5"
                                    placeholder="Ex: 24"
                                >
                                <span class="input-unit-suffix">horas</span>
                            </div>
                            <button type="button" id="btn-sched-estrutura" class="btn-etl-sched btn-sched-activate" onclick="alternarAgendamento('estrutura')">
                                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                    <circle cx="12" cy="12" r="10"></circle>
                                    <polyline points="12 6 12 12 16 14"></polyline>
                                </svg>
                                <span>Agendar</span>
                            </button>
                        </div>

                        <div id="clock-panel-estrutura" class="sched-clock-clean" style="display:none;">
                            <div class="sched-clock-clean-top">
                                <span class="sched-clock-clean-label">
                                    <span id="clock-pulse-estrutura" class="clock-live-dot dot-amber"></span>
                                    <span id="clock-label-estrutura">PRÓXIMA EXECUÇÃO EM</span>
                                </span>
                                <span id="pct-rem-estrutura" class="sched-rem-pill pill-amber">Faltam 100%</span>
                            </div>
                            <div id="clock-digits-estrutura" class="sched-clock-digits-clean">00:00:00</div>
                            <div class="sched-progress-track">
                                <div id="progress-bar-estrutura" class="sched-progress-fill fill-amber" style="width: 0%;"></div>
                            </div>
                            <div id="pct-text-estrutura" class="sched-pct-sub">Progresso: 0%</div>
                        </div>

                        <div id="info-sched-estrutura" class="sched-meta">Execução manual</div>
                    </div>

                    <div class="etl-card-footer">
                        <button type="button" class="btn-etl-run btn-run-amber" onclick="dispararETL('estrutura', this)">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                <polygon points="5 3 19 12 5 21 5 3"></polygon>
                            </svg>
                            <span>Executar Agora</span>
                        </button>
                    </div>
                </div>

                <!-- CARD 3: CENSO INTERNAÇÃO MV -->
                <div class="etl-card">
                    <div class="etl-card-header">
                        <div class="etl-card-title-wrap">
                            <div class="etl-card-icon" style="background: rgba(16, 185, 129, 0.12); color: #059669;">
                                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                    <path d="M22 12h-4l-3 9L9 3l-3 9H2"></path>
                                </svg>
                            </div>
                            <div>
                                <h4>Censo Internação MV</h4>
                                <span class="etl-card-sub">Planilha E:\Progress10\TEMP</span>
                            </div>
                        </div>
                        <span id="badge-sched-censo" class="sched-badge sched-off">MANUAL</span>
                    </div>

                    <div class="sched-box">
                        <div class="sched-controls">
                            <div class="input-unit-wrap">
                                <input
                                    type="number"
                                    id="intervalo-censo"
                                    class="sched-input"
                                    value="0.5"
                                    min="0.1"
                                    step="0.1"
                                    placeholder="Ex: 0.5"
                                >
                                <span class="input-unit-suffix">horas</span>
                            </div>
                            <button type="button" id="btn-sched-censo" class="btn-etl-sched btn-sched-activate" onclick="alternarAgendamento('censo')">
                                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                    <circle cx="12" cy="12" r="10"></circle>
                                    <polyline points="12 6 12 12 16 14"></polyline>
                                </svg>
                                <span>Agendar</span>
                            </button>
                        </div>

                        <div id="clock-panel-censo" class="sched-clock-clean" style="display:none;">
                            <div class="sched-clock-clean-top">
                                <span class="sched-clock-clean-label">
                                    <span id="clock-pulse-censo" class="clock-live-dot dot-running"></span>
                                    <span id="clock-label-censo">PRÓXIMA EXECUÇÃO EM</span>
                                </span>
                                <span id="pct-rem-censo" class="sched-rem-pill">Faltam 100%</span>
                            </div>
                            <div id="clock-digits-censo" class="sched-clock-digits-clean">00:00:00</div>
                            <div class="sched-progress-track">
                                <div id="progress-bar-censo" class="sched-progress-fill" style="width: 0%; background: linear-gradient(90deg, #059669, #34d399);"></div>
                            </div>
                            <div id="pct-text-censo" class="sched-pct-sub">Progresso: 0%</div>
                        </div>

                        <div id="info-sched-censo" class="sched-meta">Execução manual</div>
                    </div>

                    <div class="etl-card-footer">
                        <button type="button" class="btn-etl-run" style="background: #059669; color: #ffffff;" onclick="dispararETL('censo', this)">
                            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                <polygon points="5 3 19 12 5 21 5 3"></polygon>
                            </svg>
                            <span>Executar Agora</span>
                        </button>
                    </div>
                </div>
            </div>

            <!-- TERMINAL DE EXECUÇÃO -->
            <div class="dev-console-wrap" style="margin-top: 20px;">
                <div class="dev-console-header">
                    <div class="dev-console-dots">
                        <span class="dot-red"></span>
                        <span class="dot-yellow"></span>
                        <span class="dot-green"></span>
                        <span class="dev-console-title">ETL &amp; SCHEDULER LOGS</span>
                    </div>
                    <div class="dev-console-actions">
                        <label class="term-autoscroll">
                            <input type="checkbox" id="chk-terminal-autoscroll" checked> Auto-scroll
                        </label>
                        <button type="button" class="btn-term" onclick="limparTerminalWeb()">
                            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <polyline points="3 6 5 6 21 6"></polyline>
                                <path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"></path>
                            </svg>
                            <span>Limpar</span>
                        </button>
                    </div>
                </div>
                <div id="terminal-output" class="dev-terminal-body" style="height: 260px;">
                    <div class="term-line term-info">[SISTEMA] Aguardando logs...</div>
                </div>
            </div>
        </div>

        <!-- TELA 2: CONSOLE SQL (SOMENTE LEITURA) -->
        <div id="sub-sql" class="etl-subview">
            <div class="sql-console-wrap">
                <div class="sql-console-header">
                    <div class="sql-header-left">
                        <span class="sql-readonly-badge">
                            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                                <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                            </svg>
                            <span>SELECT ONLY</span>
                        </span>
                        <span class="sql-hint-tip">Ctrl+Espaço: Sugestões • Ctrl+Enter: Executar</span>
                    </div>
                    <div class="sql-toolbar">
                        <button type="button" class="btn-etl-sched btn-sched-activate" onclick="atualizarSchemaSQL(true)" title="Recarregar tabelas e colunas do banco">
                            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                <polyline points="23 4 23 10 17 10"></polyline>
                                <path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"></path>
                            </svg>
                            <span>Atualizar Tabelas</span>
                        </button>
                        <button type="button" class="btn-etl-sched btn-sched-activate" onclick="inserirExemploSQL()">
                            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <polyline points="16 18 22 12 16 6"></polyline>
                                <polyline points="8 6 2 12 8 18"></polyline>
                            </svg>
                            <span>Exemplo</span>
                        </button>
                        <button type="button" id="btn-executar-sql" class="btn-etl-run btn-run-primary" onclick="executarComandoSQL()">
                            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                <polygon points="5 3 19 12 5 21 5 3"></polygon>
                            </svg>
                            <span>Executar</span>
                        </button>
                    </div>
                </div>

                <div id="sql-tables-pills" class="sql-tables-pills" style="display: flex; flex-wrap: wrap; gap: 6px; align-items: center;"></div>

                <div class="sql-editor-box">
                    <textarea id="sql-editor"></textarea>
                </div>

                <div id="sql-feedback" class="sql-feedback" style="display:none;"></div>

                <div id="sql-result-wrap" class="sql-result-wrap" style="display:none;">
                    <table class="sql-result-table">
                        <thead id="sql-result-head"></thead>
                        <tbody id="sql-result-body"></tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</section>

<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/sql/sql.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/hint/show-hint.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/hint/sql-hint.min.js"></script>

<script>
    let ultimoLogIdTerminal = 0;
    let intervaloPollingBackend = null;
    let intervaloTickRelogio = null;
    let estadoAgendamentosCache = {};
    let sincroniaRelogioCliente = {};
    let sqlCodeMirrorEditor = null;
    let schemaTabelasCache = null;

    const TAREFAS_ETL_LISTA = ["faltas", "estrutura", "censo"];

    const SVG_CLOCK = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>`;
    const SVG_PAUSE = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="4" width="4" height="16"></rect><rect x="14" y="4" width="4" height="16"></rect></svg>`;

    function trocarSubAbaETL(idSubAba, btn) {
        document.querySelectorAll(".etl-subview").forEach(el => el.classList.remove("active"));
        document.querySelectorAll(".etl-subtab").forEach(el => el.classList.remove("active"));

        document.getElementById(idSubAba).classList.add("active");
        btn.classList.add("active");

        if (idSubAba === "sub-cargas") {
            const term = document.getElementById("terminal-output");
            if (term) term.scrollTop = term.scrollHeight;
        } else if (idSubAba === "sub-sql") {
            inicializarEditorSQLIntelliSense();
        }
    }

    function formatarHHMMSS(totalSeg) {
        const s = Math.max(0, Math.floor(totalSeg));
        const h = Math.floor(s / 3600);
        const m = Math.floor((s % 3600) / 60);
        const seg = s % 60;
        return `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}:${String(seg).padStart(2, "0")}`;
    }

    function atualizarTickVisualRelogios() {
        const agoraMs = Date.now();

        TAREFAS_ETL_LISTA.forEach(task => {
            const sync = sincroniaRelogioCliente[task];
            const clockPanel = document.getElementById(`clock-panel-${task}`);
            const digitsEl = document.getElementById(`clock-digits-${task}`);
            const labelEl = document.getElementById(`clock-label-${task}`);
            const pulseEl = document.getElementById(`clock-pulse-${task}`);
            const progBar = document.getElementById(`progress-bar-${task}`);
            const pctText = document.getElementById(`pct-text-${task}`);
            const pctRem = document.getElementById(`pct-rem-${task}`);

            if (!sync || (!sync.ativo && !sync.executando)) {
                if (clockPanel) clockPanel.style.display = "none";
                return;
            }

            if (clockPanel) clockPanel.style.display = "flex";

            if (sync.executando) {
                const decorridoExec = Math.max(0, Math.floor((agoraMs - sync.execInicioMs) / 1000));
                if (labelEl) labelEl.innerText = "SINCRONIZANDO AGORA";
                if (digitsEl) {
                    digitsEl.innerText = formatarHHMMSS(decorridoExec);
                    digitsEl.classList.add("digits-running");
                }
                if (pulseEl) pulseEl.classList.add("dot-running");
                if (progBar) {
                    progBar.style.width = "100%";
                    progBar.classList.add("bar-indeterminate");
                }
                if (pctText) pctText.innerText = "Carga em andamento";
                if (pctRem) pctRem.innerText = "Processando";
                return;
            }

            if (digitsEl) digitsEl.classList.remove("digits-running");
            if (pulseEl && task !== "censo") pulseEl.classList.remove("dot-running");
            if (progBar) progBar.classList.remove("bar-indeterminate");
            if (labelEl) labelEl.innerText = "PRÓXIMA EXECUÇÃO EM";

            const restanteSeg = Math.max(0, (sync.alvoMs - agoraMs) / 1000);
            const totalSeg = Math.max(1, sync.intervaloHoras * 3600);
            const decorridoSeg = Math.max(0, totalSeg - restanteSeg);
            const pctConcluido = Math.min(100, Math.max(0, Math.round((decorridoSeg / totalSeg) * 100)));
            const pctFaltando = Math.max(0, 100 - pctConcluido);

            if (digitsEl) digitsEl.innerText = formatarHHMMSS(restanteSeg);
            if (progBar) progBar.style.width = `${pctConcluido}%`;
            if (pctText) pctText.innerText = `Progresso: ${pctConcluido}%`;
            if (pctRem) pctRem.innerText = `Faltam ${pctFaltando}%`;
        });
    }

    async function carregarStatusAgendamentos() {
        try {
            const res = await fetch("/api/etl/agendamentos", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso || !d.agendamentos) return;

            estadoAgendamentosCache = d.agendamentos;
            const agoraClienteMs = Date.now();

            TAREFAS_ETL_LISTA.forEach(task => {
                const info = d.agendamentos[task];
                if (!info) return;

                const badge = document.getElementById(`badge-sched-${task}`);
                const btn = document.getElementById(`btn-sched-${task}`);
                const meta = document.getElementById(`info-sched-${task}`);
                const inp = document.getElementById(`intervalo-${task}`);
                if (!badge || !btn || !meta) return;

                sincroniaRelogioCliente[task] = {
                    ativo: Boolean(info.ativo),
                    executando: Boolean(info.executando),
                    intervaloHoras: Number(info.intervalo_horas || 1),
                    alvoMs: agoraClienteMs + (Number(info.tempo_restante_segundos || 0) * 1000),
                    execInicioMs: agoraClienteMs - (Number(info.executando_ha_segundos || 0) * 1000),
                };

                if (info.ativo) {
                    badge.className = "sched-badge sched-on";
                    badge.innerText = info.executando ? "RODANDO..." : `AUTO • ${info.intervalo_horas}h`;
                    btn.innerHTML = `${SVG_PAUSE}<span>Pausar</span>`;
                    btn.className = "btn-etl-sched btn-sched-stop";
                    if (inp && document.activeElement !== inp) {
                        inp.value = info.intervalo_horas;
                    }

                    if (info.executando) {
                        meta.innerHTML = `Executando rotina agendada...`
                            + (info.ultima_execucao ? ` • Última: ${info.ultima_execucao}` : "");
                    } else {
                        meta.innerHTML = `Horário alvo: <strong>${info.proxima_execucao || "--"}</strong>`
                            + (info.ultima_execucao ? ` • Última: ${info.ultima_execucao}` : "");
                    }
                } else {
                    badge.className = "sched-badge sched-off";
                    badge.innerText = info.executando ? "RODANDO..." : "MANUAL";
                    btn.innerHTML = `${SVG_CLOCK}<span>Agendar</span>`;
                    btn.className = "btn-etl-sched btn-sched-activate";
                    meta.innerHTML = info.ultima_execucao ? `Última execução: ${info.ultima_execucao}` : "Execução manual";
                }
            });

            atualizarTickVisualRelogios();
        } catch (_) {}
    }

    async function alternarAgendamento(taskName) {
        const atual = estadoAgendamentosCache[taskName];
        const estaAtivo = atual && atual.ativo;

        if (estaAtivo) {
            const res = await fetch(`/api/etl/agendamentos/${taskName}`, { method: "DELETE" });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
        } else {
            const valorRaw = document.getElementById(`intervalo-${taskName}`).value;
            const intervaloNum = parseFloat(String(valorRaw).replace(",", "."));
            if (isNaN(intervaloNum) || intervaloNum <= 0) {
                mostrarToast("Informe um intervalo válido em horas (ex: 0.5, 1, 2, 12).", true);
                return;
            }
            const res = await fetch(`/api/etl/agendamentos/${taskName}`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ intervalo_horas: intervaloNum })
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
        }
        await carregarStatusAgendamentos();
        await atualizarLogsTerminal();
    }

    async function atualizarLogsTerminal() {
        try {
            const res = await fetch(`/api/etl/terminal/logs?after_id=${ultimoLogIdTerminal}`, { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) return;

            const container = document.getElementById("terminal-output");
            if (!container) return;

            if (d.logs && d.logs.length > 0) {
                if (ultimoLogIdTerminal === 0) {
                    container.innerHTML = "";
                }
                d.logs.forEach(item => {
                    const div = document.createElement("div");
                    const classeNivel = item.nivel === "ERROR"
                        ? "term-error"
                        : item.nivel === "WARN"
                            ? "term-warn"
                            : item.nivel === "SUCCESS"
                                ? "term-success"
                                : "term-info";
                    div.className = `term-line ${classeNivel}`;
                    div.textContent = `[${item.ts}] [${item.origem}] ${item.mensagem}`;
                    container.appendChild(div);
                });
                ultimoLogIdTerminal = d.ultimo_id;

                if (document.getElementById("chk-terminal-autoscroll").checked) {
                    container.scrollTop = container.scrollHeight;
                }
            }
        } catch (_) {}
    }

    async function limparTerminalWeb() {
        await fetch("/api/etl/terminal/logs", { method: "DELETE" });
        ultimoLogIdTerminal = 0;
        const container = document.getElementById("terminal-output");
        if (container) container.innerHTML = "";
        await atualizarLogsTerminal();
    }

    async function atualizarSchemaSQL(notificar = false) {
        try {
            const res = await fetch("/api/etl/sql/schema", { cache: "no-store" });
            const d = await res.json();
            if (d.sucesso && d.tables) {
                schemaTabelasCache = d.tables;
                if (sqlCodeMirrorEditor) {
                    sqlCodeMirrorEditor.setOption("hintOptions", {
                        completeSingle: false,
                        tables: schemaTabelasCache
                    });
                }
                renderizarPilulasTabelas(schemaTabelasCache);
                if (notificar && typeof mostrarToast === "function") {
                    mostrarToast(`Schema atualizado (${Object.keys(schemaTabelasCache).length} tabelas carregadas).`);
                }
            }
        } catch (_) {}
    }

    async function inicializarEditorSQLIntelliSense() {
        if (!sqlCodeMirrorEditor && typeof CodeMirror !== "undefined") {
            const textarea = document.getElementById("sql-editor");
            sqlCodeMirrorEditor = CodeMirror.fromTextArea(textarea, {
                mode: "text/x-pgsql",
                theme: "material-darker",
                lineNumbers: true,
                matchBrackets: true,
                indentWithTabs: false,
                tabSize: 2,
                extraKeys: {
                    "Ctrl-Space": "autocomplete",
                    "Ctrl-Enter": () => executarComandoSQL(),
                    "Cmd-Enter": () => executarComandoSQL()
                },
                hintOptions: {
                    completeSingle: false,
                    tables: {}
                }
            });

            sqlCodeMirrorEditor.on("inputRead", function (cm, change) {
                if (change.origin !== "+input") return;
                if (/[a-zA-Z_.]/.test(change.text[0])) {
                    cm.showHint({ completeSingle: false });
                }
            });
        }

        // Recarrega sempre ao abrir o Console SQL para alinhar tabelas recém-criadas
        await atualizarSchemaSQL(false);

        if (sqlCodeMirrorEditor) {
            setTimeout(() => sqlCodeMirrorEditor.refresh(), 50);
        }
    }

    function renderizarPilulasTabelas(tablesMap) {
        const wrap = document.getElementById("sql-tables-pills");
        if (!wrap || !tablesMap) return;

        const nomesOrdenados = Object.keys(tablesMap).sort((a, b) => a.localeCompare(b));
        if (!nomesOrdenados.length) {
            wrap.innerHTML = "";
            return;
        }

        wrap.innerHTML = nomesOrdenados.map(tbl => {
            const cols = tablesMap[tbl] || [];
            const titleCols = cols.length ? `Colunas (${cols.length}): ${cols.join(", ")}` : tbl;
            return `<button type="button" class="sql-table-pill" title="${titleCols}" onclick="inserirSelectTabela('${tbl}')">${tbl}</button>`;
        }).join("");
    }

    function inserirSelectTabela(nomeTabela) {
        const query = `SELECT * FROM ${nomeTabela} LIMIT 50;`;
        if (sqlCodeMirrorEditor) {
            sqlCodeMirrorEditor.setValue(query);
            sqlCodeMirrorEditor.focus();
        } else {
            document.getElementById("sql-editor").value = query;
        }
    }

    function iniciarMonitoramentoETL() {
        carregarStatusAgendamentos();
        atualizarLogsTerminal();

        if (!intervaloTickRelogio) {
            intervaloTickRelogio = setInterval(() => {
                const abaEtl = document.getElementById("aba-etl");
                if (abaEtl && abaEtl.classList.contains("active")) {
                    atualizarTickVisualRelogios();
                }
            }, 1000);
        }

        if (!intervaloPollingBackend) {
            intervaloPollingBackend = setInterval(() => {
                const abaEtl = document.getElementById("aba-etl");
                if (abaEtl && abaEtl.classList.contains("active")) {
                    carregarStatusAgendamentos();
                    atualizarLogsTerminal();
                }
            }, 2500);
        }
    }

    async function dispararETL(tipo, btn) {
        btn.disabled = true;
        const htmlOriginal = btn.innerHTML;
        btn.innerHTML = `<span>Executando...</span>`;

        try {
            const res = await fetch("/api/etl/executar", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ tipo })
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            await atualizarLogsTerminal();
            await carregarStatusAgendamentos();
            if (d.sucesso) {
                // Atualiza também a lista de tabelas do Console SQL caso novas tabelas tenham sido criadas
                atualizarSchemaSQL(false);
                if (typeof carregarFaltas === "function") carregarFaltas();
                if (typeof carregarMetricasRoot === "function") carregarMetricasRoot();
            }
        } catch (e) {
            mostrarToast("Erro ao comunicar com o servidor durante o ETL.", true);
        } finally {
            btn.disabled = false;
            btn.innerHTML = htmlOriginal;
        }
    }

    function inserirExemploSQL() {
        const exemplo = "SELECT nome_unidade, qtd_internacao, atualizado_em\nFROM censo_internacao_unidades\nORDER BY qtd_internacao DESC;";
        if (sqlCodeMirrorEditor) {
            sqlCodeMirrorEditor.setValue(exemplo);
            sqlCodeMirrorEditor.focus();
        } else {
            document.getElementById("sql-editor").value = exemplo;
        }
    }

    async function executarComandoSQL() {
        const sql = (sqlCodeMirrorEditor ? sqlCodeMirrorEditor.getValue() : document.getElementById("sql-editor").value).trim();
        const btn = document.getElementById("btn-executar-sql");
        const htmlOriginal = btn.innerHTML;
        const feedback = document.getElementById("sql-feedback");
        const resultWrap = document.getElementById("sql-result-wrap");
        const thead = document.getElementById("sql-result-head");
        const tbody = document.getElementById("sql-result-body");

        if (!sql) {
            mostrarToast("Informe uma consulta SELECT.", true);
            return;
        }

        btn.disabled = true;
        btn.innerHTML = `<span>Executando...</span>`;
        feedback.style.display = "none";
        resultWrap.style.display = "none";

        try {
            const res = await fetch("/api/etl/sql/executar", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ sql })
            });
            const d = await res.json();

            feedback.style.display = "block";
            feedback.className = `sql-feedback ${d.sucesso ? "sql-ok" : "sql-err"}`;
            feedback.innerText = d.mensagem;

            if (d.sucesso && d.colunas && d.colunas.length > 0) {
                thead.innerHTML = "<tr>" + d.colunas.map(c => `<th>${c}</th>`).join("") + "</tr>";
                tbody.innerHTML = d.linhas.map(row =>
                    "<tr>" + row.map(cell => `<td>${cell === null ? '<span style="color:#94a3b8;">NULL</span>' : String(cell)}</td>`).join("") + "</tr>"
                ).join("");
                resultWrap.style.display = "block";
            }
        } catch (err) {
            feedback.style.display = "block";
            feedback.className = "sql-feedback sql-err";
            feedback.innerText = "Falha de comunicação ao executar consulta.";
        } finally {
            btn.disabled = false;
            btn.innerHTML = htmlOriginal;
        }
    }
</script>
```

### Arquivo: `app/views/html/login.html`
```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login - Análise de Faltas | FUNFARME</title>
    <script>
        // Se a página de login cair dentro de iframe, redireciona a janela inteira limpa
        if (window.top !== window.self) {
            window.top.location.href = window.location.href;
        }
    </script>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
        body { background-color: #0f172a; color: #f8fafc; display: flex; align-items: center; justify-content: center; min-height: 100vh; padding: 20px; }
        
        /* Container Principal (Logo + Card Centralizados) */
        .login-wrapper {
            display: flex;
            flex-direction: column;
            align-items: center;
            width: 100%;
            max-width: 400px;
        }

        .logo-funfarme-external {
            width: 100%;
            max-width: 400px;
            height: auto;
            object-fit: contain;
            margin-bottom: 20px;
            filter: brightness(0) invert(1);
            display: block;
            transition: transform 0.2s ease;
        }

        @media (max-width: 480px) {
            .logo-funfarme-external {
                max-width: 210px;
                margin-bottom: 16px;
            }

            .login-wrapper {
                padding: 0 10px;
            }
        }
        .logo-funfarme-external:hover {
            transform: scale(1.02);
        }

        .login-card { background: #1e293b; border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 16px; padding: 32px 24px; width: 100%; box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5); }
        .login-header { text-align: center; margin-bottom: 24px; }
        .login-icon-box { background: #0284c7; width: 44px; height: 44px; border-radius: 12px; display: flex; align-items: center; justify-content: center; margin: 0 auto 12px auto; }
        .login-header h2 { font-size: 1.3rem; color: #ffffff; margin-bottom: 4px; }
        .login-header p { font-size: 0.85rem; color: #94a3b8; }
        .form-group { margin-bottom: 16px; }
        .form-group label { display: block; font-size: 0.8rem; color: #cbd5e1; margin-bottom: 6px; font-weight: 600; }
        .form-group input { width: 100%; padding: 10px 12px; border-radius: 8px; border: 1px solid #334155; background: #0f172a; color: #ffffff; font-size: 0.9rem; outline: none; }
        .form-group input:focus { border-color: #0284c7; }
        .btn-login { width: 100%; padding: 12px; background: #0284c7; color: #ffffff; border: none; border-radius: 8px; font-weight: 700; font-size: 0.95rem; cursor: pointer; transition: background 0.2s, opacity 0.2s; margin-top: 8px; }
        .btn-login:hover { background: #0369a1; }
        .btn-login:disabled { background: #0369a1; opacity: 0.75; cursor: not-allowed; }
        .alert { padding: 10px 12px; border-radius: 8px; font-size: 0.82rem; text-align: center; margin-top: 14px; display: none; line-height: 1.4; }
        .alert-danger { background: #450a0a; color: #fca5a5; border: 1px solid #7f1d1d; }
        .alert-warning { background: #451a03; color: #fcd34d; border: 1px solid #92400e; margin-top: 0; margin-bottom: 16px; }
        .first-access-box { text-align: center; margin-top: 18px; padding-top: 16px; border-top: 1px solid rgba(255, 255, 255, 0.08); font-size: 0.82rem; color: #94a3b8; }
        .first-access-box a { color: #38bdf8; text-decoration: none; font-weight: 600; }
        .first-access-box a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <div class="login-wrapper">
        <!-- LOGO DA FUNFARME POSICIONADA FORA DO CARD -->
        <img src="/logo-funfarme" alt="Logo FUNFARME" class="logo-funfarme-external">

        <!-- CARTÃO DE LOGIN -->
        <div class="login-card">
            <div class="login-header">
                <div class="login-icon-box">
                    <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                        <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                    </svg>
                </div>
                <h2>Análise de Faltas</h2>
                <p>Informe seu crachá e senha para acessar</p>
            </div>

            <div id="alert-session" class="alert alert-warning"></div>

            <form id="form-login">
                <div class="form-group">
                    <label for="cracha">Crachá</label>
                    <input type="text" id="cracha" inputmode="numeric" required placeholder="Digite seu número de crachá" autocomplete="username" />
                </div>

                <div class="form-group">
                    <label for="senha">Senha</label>
                    <input type="password" id="senha" required placeholder="••••••••" autocomplete="current-password" />
                </div>

                <button type="submit" class="btn-login">Entrar no Sistema</button>
            </form>

            <div id="alert-error" class="alert alert-danger"></div>

            <div class="first-access-box">
                Recebeu um convite do RH? <a href="/primeiro-acesso">Ativar primeiro acesso</a>
            </div>
        </div>
    </div>

    <script>
        (function verificarMotivoDesconexao() {
            const params = new URLSearchParams(window.location.search);
            const motivo = params.get("motivo");
            if (!motivo) return;

            const mensagens = {
                outro_dispositivo: "Sua conta foi conectada em outro dispositivo. Esta sessão foi encerrada por segurança.",
                inatividade: "Sua sessão foi encerrada após 30 minutos de inatividade. Faça login novamente.",
                bloqueado: "Seu acesso foi desativado. Contate o RH."
            };

            const box = document.getElementById("alert-session");
            if (mensagens[motivo]) {
                box.innerText = mensagens[motivo];
                box.style.display = "block";
            }

            window.history.replaceState({}, document.title, window.location.pathname);
        })();

        document.getElementById("form-login").addEventListener("submit", async (e) => {
            e.preventDefault();
            const btnSubmit = e.target.querySelector(".btn-login");
            if (btnSubmit.disabled) return;

            const cracha = document.getElementById("cracha").value.trim();
            const senha = document.getElementById("senha").value;
            const alertBox = document.getElementById("alert-error");
            const sessionBox = document.getElementById("alert-session");

            alertBox.style.display = "none";
            sessionBox.style.display = "none";
            btnSubmit.disabled = true;
            btnSubmit.innerText = "Autenticando...";

            try {
                const res = await fetch("/api/login", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ cracha, senha })
                });

                const data = await res.json();

                if (res.ok && data.sucesso) {
                    window.top.location.href = "/";
                } else {
                    alertBox.innerText = data.mensagem || "Erro ao efetuar login.";
                    alertBox.style.display = "block";
                    btnSubmit.disabled = false;
                    btnSubmit.innerText = "Entrar no Sistema";
                }
            } catch (err) {
                alertBox.innerText = "Erro na conexão com o servidor.";
                alertBox.style.display = "block";
                btnSubmit.disabled = false;
                btnSubmit.innerText = "Entrar no Sistema";
            }
        });
    </script>
</body>
</html>
```

### Arquivo: `app/views/html/mapa_assistencial.html`
```html
<section id="aba-mapa-assistencial" class="tab-content">
    <div class="mapa-toolbar-premium">
        <!-- LINHA SUPERIOR: TÍTULO + ALTERNADOR DE VISÃO (EXCLUSIVO ROOT) -->
        <div class="mapa-header-row">
            <div>
                <h2 class="panel-title" style="margin-bottom: 3px;">
                    {{ 'Integrada • Mapa Assistencial' if perfil == 'GESTOR' else 'Mapa Assistencial • Monitoramento Executivo' }}
                </h2>
                <div style="font-size: 0.78rem; color: #64748b;" id="mapa-subtitulo-sync">
                    Cruzamento em tempo real: Censo Hospitalar × Programação Assistencial
                </div>
            </div>

            {% if perfil == 'ROOT' %}
            <div class="mapa-view-switcher" role="group" aria-label="Modo de visualização">
                <button type="button" class="mapa-view-btn active" data-view="PREDIO" onclick="alternarModoVisualizacaoMapa('PREDIO', this)">
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <rect x="4" y="2" width="16" height="20" rx="2"></rect>
                        <line x1="9" y1="6" x2="9.01" y2="6"></line>
                        <line x1="15" y1="6" x2="15.01" y2="6"></line>
                        <line x1="9" y1="10" x2="9.01" y2="10"></line>
                        <line x1="15" y1="10" x2="15.01" y2="10"></line>
                        <line x1="9" y1="14" x2="9.01" y2="14"></line>
                        <line x1="15" y1="14" x2="15.01" y2="14"></line>
                    </svg>
                    <span>Estrutura por Andar</span>
                </button>
                <button type="button" class="mapa-view-btn" data-view="MATRIZ" onclick="alternarModoVisualizacaoMapa('MATRIZ', this)">
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <rect x="3" y="3" width="7" height="7" rx="1.5"></rect>
                        <rect x="14" y="3" width="7" height="7" rx="1.5"></rect>
                        <rect x="14" y="14" width="7" height="7" rx="1.5"></rect>
                        <rect x="3" y="14" width="7" height="7" rx="1.5"></rect>
                    </svg>
                    <span>Matriz de Criticidade</span>
                </button>
            </div>
            {% endif %}
        </div>

        <!-- PÍLULAS INTERATIVAS DIFERENCIADAS POR PERFIL (ROOT = CRITICIDADE | GESTOR = LEITOS/COLAB) -->
        {% if perfil == 'ROOT' %}
        <div id="mapa-indice-pills-bar" style="display:flex; flex-wrap:wrap; align-items:center; gap:8px; padding:8px 12px; border-radius:12px; background:#f1f5f9; border:1px solid #dbe4f0; font-size:0.74rem; font-weight:700;">
            <span style="color:#475569; text-transform:uppercase; letter-spacing:0.04em; margin-right:4px;">Criticidade (Pac / Colab):</span>

            <button type="button" class="mapa-indice-pill" data-faixa="BAIXO" onclick="toggleFiltroPillMapa('BAIXO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:4px 11px; border-radius:999px; background:#dcfce7; color:#15803d; border:1.5px solid #86efac; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#16a34a;"></span>
                <span>Risco Baixo (≤ 6)</span>
            </button>

            <button type="button" class="mapa-indice-pill" data-faixa="MEDIO" onclick="toggleFiltroPillMapa('MEDIO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:4px 11px; border-radius:999px; background:#fef3c7; color:#b45309; border:1.5px solid #fcd34d; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#f59e0b;"></span>
                <span>Risco Médio (&gt; 6 e &lt; 8)</span>
            </button>

            <button type="button" class="mapa-indice-pill" data-faixa="ALTO" onclick="toggleFiltroPillMapa('ALTO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:4px 11px; border-radius:999px; background:#fee2e2; color:#b91c1c; border:1.5px solid #fca5a5; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#dc2626;"></span>
                <span>Risco Alto (≥ 8)</span>
            </button>

            <button type="button" id="btn-limpar-filtro-indice" onclick="limparFiltroPillMapa()"
                style="display:none; align-items:center; gap:4px; padding:4px 10px; border-radius:999px; background:#334155; color:#ffffff; border:none; cursor:pointer; font-weight:700; font-size:0.72rem; margin-left:auto;">
                <span>× Limpar filtro</span>
            </button>
        </div>
        {% else %}
        <div id="mapa-indice-pills-bar" style="display:flex; flex-wrap:wrap; align-items:center; gap:8px; padding:8px 12px; border-radius:12px; background:#f1f5f9; border:1px solid #dbe4f0; font-size:0.74rem; font-weight:700;">
            <span style="color:#475569; text-transform:uppercase; letter-spacing:0.04em; margin-right:4px;">Índice Leitos / Colaborador:</span>

            <button type="button" class="mapa-indice-pill" data-faixa="BAIXO" onclick="toggleFiltroPillMapa('BAIXO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:4px 11px; border-radius:999px; background:#dcfce7; color:#15803d; border:1.5px solid #86efac; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#16a34a;"></span>
                <span>Sobra (&lt; 5,5)</span>
            </button>

            <button type="button" class="mapa-indice-pill" data-faixa="ADEQUADO" onclick="toggleFiltroPillMapa('ADEQUADO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:4px 11px; border-radius:999px; background:#dbeafe; color:#1d4ed8; border:1.5px solid #93c5fd; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#2563eb;"></span>
                <span>Adequado (5,5 até 6,5)</span>
            </button>

            <button type="button" class="mapa-indice-pill" data-faixa="MEDIO" onclick="toggleFiltroPillMapa('MEDIO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:4px 11px; border-radius:999px; background:#fef3c7; color:#c2410c; border:1.5px solid #fcd34d; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#ea580c;"></span>
                <span>Sem sobra (&gt; 6,5 até 7)</span>
            </button>

            <button type="button" class="mapa-indice-pill" data-faixa="ALTO" onclick="toggleFiltroPillMapa('ALTO')"
                style="display:inline-flex; align-items:center; gap:6px; padding:4px 11px; border-radius:999px; background:#fee2e2; color:#b91c1c; border:1.5px solid #fca5a5; cursor:pointer; font-weight:700; font-size:0.74rem; transition:all 0.15s ease;">
                <span style="width:8px; height:8px; border-radius:50%; background:#dc2626;"></span>
                <span>Déficit (&gt; 7)</span>
            </button>

            <button type="button" id="btn-limpar-filtro-indice" onclick="limparFiltroPillMapa()"
                style="display:none; align-items:center; gap:4px; padding:4px 10px; border-radius:999px; background:#334155; color:#ffffff; border:none; cursor:pointer; font-weight:700; font-size:0.72rem; margin-left:auto;">
                <span>× Limpar filtro</span>
            </button>
        </div>
        {% endif %}

        <!-- BARRA DE FILTROS ENXUTA E UNIFICADA -->
        <div class="mapa-filtros-premium-bar">
            <!-- COMPLEXO HOSPITALAR -->
            <div class="mapa-filter-pill-group" role="group" aria-label="Complexo">
                <button type="button" class="mapa-comp-btn active" data-comp="HB" onclick="selecionarComplexoMapa('HB', this)">Hospital de Base (HB)</button>
                <button type="button" class="mapa-comp-btn" data-comp="HCM" onclick="selecionarComplexoMapa('HCM', this)">HCM</button>
                <button type="button" class="mapa-comp-btn" data-comp="TODOS" onclick="selecionarComplexoMapa('TODOS', this)">Todos</button>
            </div>

            <!-- CONTROLES LIMPOS E ALINHADOS -->
            <div class="mapa-filtros-controls">
                <!-- SELECT ÚNICO PARA AGRUPAMENTOS DO KANBAN (UTI / ENFERMARIA SUS / ENFERMARIA COV / ETC.) -->
                <select id="mapa-filtro-grupo-select" class="mapa-premium-select" onchange="aoMudarSelectGrupoKanban(this.value)" title="Filtrar por Agrupamento Assistencial (Kanban)">
                    <option value="TODOS" selected>Setores: Todos</option>
                </select>

                {% if perfil == 'ROOT' %}
                <select id="mapa-filtro-indicador" class="mapa-premium-select" onchange="aoMudarSelectIndicadorMapa(this.value)" title="Modo de exibição dos indicadores nos cartões">
                    <option value="AMBOS" selected>Exibir: Ocupação + Criticidade</option>
                    <option value="CRITICIDADE">Exibir: Apenas Criticidade (Pac/Colab)</option>
                    <option value="OCUPACAO">Exibir: Apenas Ocupação (%)</option>
                    <option value="CRITICIDADE_75">Exibir: Criticidade &gt; 75% Ocupação</option>
                </select>
                {% endif %}

                <div class="mapa-input-icon-wrap">
                    <input type="date" id="mapa-filtro-data" class="mapa-premium-input" onchange="carregarMapaAssistencial()" title="Data de referência">
                </div>

                <div class="mapa-input-icon-wrap">
                    <select id="mapa-filtro-turno" class="mapa-premium-select" onchange="carregarMapaAssistencial()" title="Turno">
                        <option value="DIURNO" selected>Turno Diurno</option>
                        <option value="NOTURNO">Turno Noturno</option>
                    </select>
                </div>

                <div class="mapa-input-icon-wrap mapa-search-wrap">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3">
                        <circle cx="11" cy="11" r="8"></circle>
                        <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
                    </svg>
                    <input type="text" id="mapa-filtro-busca" class="mapa-premium-search" placeholder="Filtrar unidade..." oninput="renderizarVisualizacaoMapa()">
                </div>

                <button type="button" class="mapa-btn-refresh" onclick="carregarMapaAssistencial()">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                        <polyline points="23 4 23 10 17 10"></polyline>
                        <path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"></path>
                    </svg>
                    <span>Atualizar</span>
                </button>
            </div>
        </div>
    </div>

    <!-- CONTAINER DINÂMICO (PRÉDIO OU MATRIZ DE CRITICIDADE) -->
    <div id="mapa-predios-container">
        <div style="text-align:center; padding: 40px; color:#64748b;">Carregando estrutura hospitalar...</div>
    </div>
</section>

<!-- MODAL DETALHE EXECUTIVO DA UNIDADE -->
<div id="modal-detalhe-unidade-mapa" class="modal-backdrop">
    <div class="modal-card" style="max-width: 630px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3 id="mu-titulo">--</h3>
                <div class="modal-info" id="mu-subtitulo">--</div>
            </div>
            <div style="display:flex; align-items:center; gap:8px;">
                {% if perfil == 'ROOT' %}
                <button type="button" class="btn btn-primary btn-sm" onclick="abrirModalRegistroOcorrenciaMapa()">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path>
                        <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path>
                    </svg>
                    <span>Registro de Ocorrência</span>
                </button>
                {% endif %}
                <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalUnidadeMapa()">Fechar</button>
            </div>
        </div>

        <div class="modal-body-scroll" id="mu-conteudo"></div>
    </div>
</div>

{% if perfil == 'ROOT' %}
<!-- MODAL REGISTRO DE OCORRÊNCIA & CONDUTA APLICADA (EXCLUSIVO ROOT) -->
<div id="modal-registro-ocorrencia-mapa" class="modal-backdrop modal-top">
    <div class="modal-card" style="max-width: 560px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3>Registro de Ocorrência</h3>
                <div class="modal-info" id="ro-subtitulo">--</div>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalRegistroOcorrenciaMapa()">Fechar</button>
        </div>

        <form id="form-registro-ocorrencia-mapa" onsubmit="salvarRegistroOcorrenciaMapa(event)" class="modal-body-scroll" style="display:flex; flex-direction:column; gap:16px;">
            <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                <div style="font-size:0.84rem; font-weight:800; color:#0f172a; margin-bottom:4px;">
                    Ocorrências *
                </div>
                <div style="font-size:0.74rem; color:#64748b; margin-bottom:10px;">
                    Selecione uma ou ambas as opções caso a ocorrência se enquadre nos dois casos
                </div>

                <div style="display:grid; grid-template-columns: 1fr 1fr; gap:10px;">
                    <label class="ro-check-card">
                        <input type="checkbox" id="ro-chk-ausencia">
                        <span>Ausência</span>
                    </label>
                    <label class="ro-check-card">
                        <input type="checkbox" id="ro-chk-cancelamento">
                        <span>Cancelamento de empréstimo</span>
                    </label>
                </div>
            </div>

            <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                <div style="font-size:0.84rem; font-weight:800; color:#0f172a; margin-bottom:10px;">
                    Condutas *
                </div>
                <div id="ro-lista-condutas-dinamica" style="display:flex; flex-direction:column; gap:8px;"></div>
            </div>

            <div class="modal-actions" style="margin-top:4px;">
                <button type="button" class="btn btn-secondary" onclick="fecharModalRegistroOcorrenciaMapa()">Cancelar</button>
                <button type="submit" id="btn-salvar-ro-mapa" class="btn btn-success">Salvar Conduta</button>
            </div>
        </form>
    </div>
</div>
{% endif %}

<script>
    let mapaAssistencialData = null;
    let complexoSelecionadoMapa = "HB";
    let grupoAssistencialAtivo = "TODOS";
    let GRUPOS_CC_MAPA = {};
    let modoVisualizacaoMapa = "PREDIO";
    let focoMetricaMapa = "AMBOS";
    let filtroPillAtivo = "TODOS";
    let unidadesMapaIndex = new Map();
    let unidadeModalAtual = null;

    const PESO_ALERTA = {
        ALTO: 1,
        MEDIO: 2,
        ADEQUADO: 3,
        BAIXO: 4,
        PENDENTE: 5
    };

    const ESTILO_PILL_INDICE = {
        BAIXO:    { bg: "#dcfce7", bgAtivo: "#16a34a", color: "#15803d", border: "#86efac" },
        ADEQUADO: { bg: "#dbeafe", bgAtivo: "#2563eb", color: "#1d4ed8", border: "#93c5fd" },
        MEDIO:    { bg: "#fef3c7", bgAtivo: "#ea580c", color: "#c2410c", border: "#fcd34d" },
        ALTO:     { bg: "#fee2e2", bgAtivo: "#dc2626", color: "#b91c1c", border: "#fca5a5" }
    };

    /**
     * Normalização robusta para comparar nomes de setores entre Kanban e Censo MV:
     * ignora diferença entre º (\u00ba) e ° (\u00b0), acentos, pontos, traços e espaços duplos.
     */
    function _normalizarChaveCC(nome) {
        return String(nome || "")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .replace(/[º°]/g, "O")
            .toUpperCase()
            .replace(/[^A-Z0-9]+/g, " ")
            .replace(/\s+/g, " ")
            .trim();
    }

    async function carregarGruposKanbanMapa() {
        const selGrupo = document.getElementById("mapa-filtro-grupo-select");
        if (!selGrupo) return;

        try {
            const res = await fetch("/api/mapa-assistencial/agrupamentos", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso || !Array.isArray(d.grupos)) return;

            GRUPOS_CC_MAPA = {};
            const opcoesHtml = ['<option value="TODOS">Setores: Todos</option>'];

            d.grupos.forEach(g => {
                const listaUnidades = g.unidades || [];
                GRUPOS_CC_MAPA[g.codigo] = new Set(listaUnidades.map(_normalizarChaveCC));
                opcoesHtml.push(`<option value="${g.codigo}">Grupo: ${g.label} (${listaUnidades.length})</option>`);
            });

            selGrupo.innerHTML = opcoesHtml.join("");

            if (grupoAssistencialAtivo !== "TODOS" && GRUPOS_CC_MAPA[grupoAssistencialAtivo]) {
                selGrupo.value = grupoAssistencialAtivo;
            } else {
                grupoAssistencialAtivo = "TODOS";
                selGrupo.value = "TODOS";
            }
        } catch (_) {}
    }

    function aoMudarSelectGrupoKanban(valor) {
        grupoAssistencialAtivo = valor || "TODOS";

        if (grupoAssistencialAtivo !== "TODOS") {
            const setGrupo = GRUPOS_CC_MAPA[grupoAssistencialAtivo];
            if (setGrupo && complexoSelecionadoMapa !== "TODOS") {
                const temNoComplexoAtual = Array.from(setGrupo).some(nome =>
                    complexoSelecionadoMapa === "HB" ? nome.startsWith("HB ") : nome.startsWith("HCM ")
                );
                if (!temNoComplexoAtual) {
                    complexoSelecionadoMapa = "TODOS";
                    document.querySelectorAll(".mapa-comp-btn").forEach(b => {
                        b.classList.toggle("active", b.getAttribute("data-comp") === "TODOS");
                    });
                }
            }
        }

        renderizarVisualizacaoMapa();
    }

    function avaliarIndicadoresUnidade(u) {
        if (!u || !u.programado) {
            return {
                programado: false,
                acima75Ocup: false,
                indiceLeitos: { codigo: "PENDENTE", label: "Pendente", cor: "#64748b", badgeCls: "pend", valorFmt: "--", pctAltura: 0 },
                riscoPac: { codigo: "PENDENTE", label: "Pendente", cor: "#64748b", badgeCls: "pend", scoreFmt: "--", pctAltura: 0 },
                ocupacao: { codigo: "PENDENTE", label: "Pendente", cor: "#64748b", badgeCls: "pend", pctFmt: "--", pctAltura: 0 }
            };
        }

        // Índice Leitos / Colaborador (usado no filtro clicável e nos cartões do GESTOR)
        const leitosCol = Number(u.leitos_por_colaborador || 0);
        const leitosColFmt = leitosCol.toLocaleString("pt-BR", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
        const pctAlturaLeitos = Math.min(100, Math.max(14, Math.round((leitosCol / 10) * 100)));

        let indiceLeitos;
        if (leitosCol > 7.0) {
            indiceLeitos = { codigo: "ALTO", label: "Déficit", cor: "#ef4444", badgeCls: "crit", valorFmt: leitosColFmt, pctAltura: pctAlturaLeitos };
        } else if (leitosCol > 6.5) {
            indiceLeitos = { codigo: "MEDIO", label: "Sem sobra", cor: "#ea580c", badgeCls: "warn", valorFmt: leitosColFmt, pctAltura: pctAlturaLeitos };
        } else if (leitosCol >= 5.5) {
            indiceLeitos = { codigo: "ADEQUADO", label: "Adequado", cor: "#2563eb", badgeCls: "info", valorFmt: leitosColFmt, pctAltura: pctAlturaLeitos };
        } else {
            indiceLeitos = { codigo: "BAIXO", label: "Sobra", cor: "#10b981", badgeCls: "ok", valorFmt: leitosColFmt, pctAltura: pctAlturaLeitos };
        }

        // Score Criticidade Pac/Colab (usado no filtro clicável e nos cartões do ROOT)
        const score = Number(u.pacientes_por_colaborador || 0);
        const scoreFmt = score.toLocaleString("pt-BR", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
        const pctAlturaPac = Math.min(100, Math.max(14, Math.round((score / 10) * 100)));

        let riscoPac;
        if (score >= 8) {
            riscoPac = { codigo: "ALTO", label: "Risco alto", cor: "#ef4444", badgeCls: "crit", scoreFmt, pctAltura: pctAlturaPac };
        } else if (score > 6) {
            riscoPac = { codigo: "MEDIO", label: "Risco médio", cor: "#f59e0b", badgeCls: "warn", scoreFmt, pctAltura: pctAlturaPac };
        } else {
            riscoPac = { codigo: "BAIXO", label: "Risco baixo", cor: "#10b981", badgeCls: "ok", scoreFmt, pctAltura: pctAlturaPac };
        }

        // Taxa de Ocupação (ROOT)
        const taxa = Number(u.taxa_ocupacao || 0);
        const pctFmt = `${Math.round(taxa)}%`;
        const pctAlturaOcup = Math.min(100, Math.max(14, Math.round(taxa)));
        const acima75Ocup = taxa > 75;

        let ocupacao;
        if (taxa >= 95) {
            ocupacao = { codigo: "ALTO", label: "Ocup. crítica", cor: "#ef4444", badgeCls: "crit", pctFmt, pctAltura: pctAlturaOcup };
        } else if (taxa > 75) {
            ocupacao = { codigo: "MEDIO", label: "Ocup. > 75%", cor: "#f59e0b", badgeCls: "warn", pctFmt, pctAltura: pctAlturaOcup };
        } else {
            ocupacao = { codigo: "BAIXO", label: "Ocup. normal", cor: "#10b981", badgeCls: "ok", pctFmt, pctAltura: pctAlturaOcup };
        }

        return {
            programado: true,
            acima75Ocup,
            indiceLeitos,
            riscoPac,
            ocupacao
        };
    }

    function atualizarVisualPillsMapa() {
        document.querySelectorAll(".mapa-indice-pill").forEach(btn => {
            const faixa = btn.getAttribute("data-faixa");
            const est = ESTILO_PILL_INDICE[faixa];
            if (!est) return;
            const ativo = (filtroPillAtivo === faixa);
            const esmaecido = (filtroPillAtivo !== "TODOS" && !ativo);

            btn.style.background = ativo ? est.bgAtivo : est.bg;
            btn.style.color = ativo ? "#ffffff" : est.color;
            btn.style.borderColor = ativo ? est.bgAtivo : est.border;
            btn.style.boxShadow = ativo ? "0 2px 8px rgba(15, 23, 42, 0.18)" : "none";
            btn.style.opacity = esmaecido ? "0.55" : "1";
        });

        const btnLimpar = document.getElementById("btn-limpar-filtro-indice");
        if (btnLimpar) {
            btnLimpar.style.display = (filtroPillAtivo !== "TODOS") ? "inline-flex" : "none";
        }
    }

    function toggleFiltroPillMapa(faixa) {
        filtroPillAtivo = (filtroPillAtivo === faixa) ? "TODOS" : faixa;
        atualizarVisualPillsMapa();
        renderizarVisualizacaoMapa();
    }

    function limparFiltroPillMapa() {
        filtroPillAtivo = "TODOS";
        atualizarVisualPillsMapa();
        renderizarVisualizacaoMapa();
    }

    function alternarModoVisualizacaoMapa(modo, btn) {
        if (PERFIL_LOGADO !== "ROOT") {
            modoVisualizacaoMapa = "PREDIO";
            return;
        }
        modoVisualizacaoMapa = modo;
        document.querySelectorAll(".mapa-view-btn").forEach(b => b.classList.remove("active"));
        if (btn) btn.classList.add("active");
        renderizarVisualizacaoMapa();
    }

    function selecionarComplexoMapa(comp, btn) {
        complexoSelecionadoMapa = comp;
        document.querySelectorAll(".mapa-comp-btn").forEach(b => b.classList.remove("active"));
        if (btn) btn.classList.add("active");
        renderizarVisualizacaoMapa();
    }

    function aoMudarSelectIndicadorMapa(valor) {
        focoMetricaMapa = valor || "AMBOS";
        renderizarVisualizacaoMapa();
    }

    async function carregarMapaAssistencial() {
        const container = document.getElementById("mapa-predios-container");
        if (!container) return;

        const inpData = document.getElementById("mapa-filtro-data");
        const selTurno = document.getElementById("mapa-filtro-turno");
        const params = new URLSearchParams();
        if (inpData && inpData.value) params.set("data", inpData.value);
        if (selTurno && selTurno.value) params.set("turno", selTurno.value);

        container.innerHTML = '<div style="text-align:center; padding: 40px; color:#64748b;">Carregando dados assistenciais...</div>';

        const endpointMapa = (PERFIL_LOGADO === "GESTOR")
            ? "/api/gestor/mapa-integrado"
            : "/api/root/mapa-assistencial";

        try {
            const [res] = await Promise.all([
                fetch(`${endpointMapa}?${params.toString()}`, { cache: "no-store" }),
                carregarGruposKanbanMapa()
            ]);
            const d = await res.json();
            if (!d.sucesso) {
                container.innerHTML = `<div style="text-align:center; padding: 32px; color:#dc2626;">${d.mensagem}</div>`;
                return;
            }

            mapaAssistencialData = d;
            if (inpData && !inpData.value && d.data_iso) {
                inpData.value = d.data_iso;
            }

            if (typeof atualizarCardsAssistenciaisVisaoGlobal === "function") {
                atualizarCardsAssistenciaisVisaoGlobal(d);
            }

            const r = d.resumo || {};
            document.getElementById("mapa-subtitulo-sync").innerText =
                `Data: ${d.data_br} • Turno: ${d.turno} • Programadas: ${r.unidades_programadas}/${r.total_unidades}` +
                (r.censo_atualizado_em ? ` • Último Censo MV: ${r.censo_atualizado_em}` : "");

            renderizarVisualizacaoMapa();
        } catch (err) {
            container.innerHTML = '<div style="text-align:center; padding: 32px; color:#dc2626;">Erro ao carregar mapa assistencial.</div>';
        }
    }

    function renderizarVisualizacaoMapa() {
        if (!mapaAssistencialData) return;

        const complexosDoEscopo = (mapaAssistencialData.complexos || []).filter(c =>
            complexoSelecionadoMapa === "TODOS" || c.complexo === complexoSelecionadoMapa
        );

        if (PERFIL_LOGADO === "ROOT" && modoVisualizacaoMapa === "MATRIZ") {
            renderizarMatrizCriticidade(complexosDoEscopo);
        } else {
            renderizarPredioMapa(complexosDoEscopo);
        }
    }

    function _formatarNomeUnidadeMatriz(nome) {
        return String(nome || "")
            .replace(/^HB\s*-\s*/i, "")
            .replace(/^HCM\s*-\s*/i, "")
            .trim();
    }

    function _unidadePassaFiltros(u, avaliacao, termo) {
        if (termo && !u.nome_unidade.toLowerCase().includes(termo)) {
            return false;
        }

        if (grupoAssistencialAtivo !== "TODOS") {
            const setGrupo = GRUPOS_CC_MAPA[grupoAssistencialAtivo];
            const chaveNormalizada = _normalizarChaveCC(u.nome_unidade);
            if (!setGrupo || !setGrupo.has(chaveNormalizada)) {
                return false;
            }
        }

        if (filtroPillAtivo !== "TODOS") {
            if (!u.programado) return false;
            if (PERFIL_LOGADO === "ROOT") {
                return avaliacao.riscoPac.codigo === filtroPillAtivo;
            }
            return avaliacao.indiceLeitos.codigo === filtroPillAtivo;
        }

        return true;
    }

    function _mensagemVazioFiltroMapa() {
        if (grupoAssistencialAtivo !== "TODOS") {
            const sel = document.getElementById("mapa-filtro-grupo-select");
            const nomeGrp = sel?.options[sel.selectedIndex]?.text || grupoAssistencialAtivo;
            return `
                <div style="text-align:center; padding: 32px; color:#64748b; line-height:1.6;">
                    <strong>Nenhuma unidade visível para "${nomeGrp}" com os filtros atuais.</strong><br>
                    <span style="font-size:0.8rem;">Verifique se os setores deste grupo estão ativados em <em>Configuração Global → Mapeamento Centro Custo</em> ou organizados no <em>Agrupamento Kanban</em>.</span>
                </div>
            `;
        }
        return '<div style="text-align:center; padding: 32px; color:#64748b;">Nenhuma unidade encontrada com o filtro aplicado.</div>';
    }

    /* =========================================================================
       MODO 2: MATRIZ DE CRITICIDADE (EXCLUSIVO ROOT)
       ========================================================================= */
    function renderizarMatrizCriticidade(complexosFiltrados) {
        const container = document.getElementById("mapa-predios-container");
        const termo = (document.getElementById("mapa-filtro-busca")?.value || "").toLowerCase().trim();

        unidadesMapaIndex.clear();
        const todasUnidades = [];

        complexosFiltrados.forEach(comp => {
            (comp.andares || []).forEach(andar => {
                (andar.blocos || []).forEach(bloco => {
                    (bloco.unidades || []).forEach(u => {
                        const avaliacao = avaliarIndicadoresUnidade(u);
                        const enriquecida = {
                            ...u,
                            avaliacao,
                            complexo_cod: comp.complexo,
                            andar_label: andar.andar_label
                        };
                        unidadesMapaIndex.set(u.nome_unidade, enriquecida);

                        if (_unidadePassaFiltros(u, avaliacao, termo)) {
                            todasUnidades.push(enriquecida);
                        }
                    });
                });
            });
        });

        if (!todasUnidades.length) {
            container.innerHTML = _mensagemVazioFiltroMapa();
            return;
        }

        todasUnidades.sort((a, b) => {
            if (focoMetricaMapa === "OCUPACAO") {
                const pA = PESO_ALERTA[a.avaliacao.ocupacao.codigo] || 9;
                const pB = PESO_ALERTA[b.avaliacao.ocupacao.codigo] || 9;
                if (pA !== pB) return pA - pB;
                return (b.taxa_ocupacao || 0) - (a.taxa_ocupacao || 0);
            }
            if (focoMetricaMapa === "CRITICIDADE_75") {
                const a75 = a.avaliacao.acima75Ocup ? 0 : 1;
                const b75 = b.avaliacao.acima75Ocup ? 0 : 1;
                if (a75 !== b75) return a75 - b75;
                if ((b.taxa_ocupacao || 0) !== (a.taxa_ocupacao || 0)) {
                    return (b.taxa_ocupacao || 0) - (a.taxa_ocupacao || 0);
                }
            }
            const pA = PESO_ALERTA[a.avaliacao.riscoPac.codigo] || 9;
            const pB = PESO_ALERTA[b.avaliacao.riscoPac.codigo] || 9;
            if (pA !== pB) return pA - pB;
            return (b.pacientes_por_colaborador || 0) - (a.pacientes_por_colaborador || 0);
        });

        const nodesHtml = todasUnidades.map(u => {
            const av = u.avaliacao;
            const rp = av.riscoPac;
            const oc = av.ocupacao;
            const nomeExibicao = _formatarNomeUnidadeMatriz(u.nome_unidade);
            const ca = u.conduta_assistencial;

            const condutaBadgeMatriz = ca
                ? `<span class="matriz-conduta-pill" title="Conduta Aplicada: ${ca.resumo_completo}">✓ Conduta Aplicada</span>`
                : "";

            let indicadorTopo = rp;
            if (focoMetricaMapa === "OCUPACAO") {
                indicadorTopo = oc;
            } else if (focoMetricaMapa === "CRITICIDADE_75") {
                indicadorTopo = (u.programado && av.acima75Ocup)
                    ? { codigo: oc.codigo, label: `${oc.pctFmt} (>75%)`, cor: oc.cor }
                    : rp;
            }

            const bordaCardCls = `risco-borda-${indicadorTopo.codigo}`;
            const esmaecido75 = (focoMetricaMapa === "CRITICIDADE_75" && u.programado && !av.acima75Ocup) ? "is-below-75" : "";

            const tooltip = u.programado
                ? `${u.nome_unidade} (${u.andar_label}) • Ocupação: ${u.taxa_ocupacao}% • Pac/Colab: ${u.pacientes_por_colaborador} (${rp.label})` + (ca ? ` • Conduta: ${ca.resumo_completo}` : "")
                : `${u.nome_unidade} (${u.andar_label}) • Sem programação no turno` + (ca ? ` • Conduta: ${ca.resumo_completo}` : "");

            const colOcupHtml = `
                <div class="dot-col-box">
                    <span class="dot-col-val" style="color:${u.programado ? oc.cor : '#94a3b8'};">${oc.pctFmt}</span>
                    <div class="dot-col-track">
                        <div class="dot-col-fill" style="height:${oc.pctAltura}%; background:${oc.cor};"></div>
                    </div>
                    <span class="dot-col-lbl">OCUP.</span>
                </div>
            `;

            const colPacHtml = `
                <div class="dot-col-box">
                    <span class="dot-col-val" style="color:${u.programado ? rp.cor : '#94a3b8'};">${rp.scoreFmt}</span>
                    <div class="dot-col-track">
                        <div class="dot-col-fill" style="height:${rp.pctAltura}%; background:${rp.cor};"></div>
                    </div>
                    <span class="dot-col-lbl">PAC/COL</span>
                </div>
            `;

            let stageHtml = "";
            if (focoMetricaMapa === "CRITICIDADE") {
                stageHtml = `<div class="dot-cols-stage single-col">${colPacHtml}</div>`;
            } else if (focoMetricaMapa === "OCUPACAO" || focoMetricaMapa === "CRITICIDADE_75") {
                stageHtml = `<div class="dot-cols-stage single-col">${colOcupHtml}</div>`;
            } else {
                stageHtml = `<div class="dot-cols-stage">${colOcupHtml}${colPacHtml}</div>`;
            }

            return `
                <button
                    type="button"
                    class="matriz-dot-node ${bordaCardCls} ${esmaecido75}"
                    title="${tooltip}"
                    onclick="abrirDetalheUnidadeMapa('${u.nome_unidade.replace(/'/g, "\\'")}')"
                >
                    <div class="dot-node-top">
                        <span class="dot-circle-indicator" style="background:${indicadorTopo.cor};"></span>
                        <span class="dot-risk-tag" style="color:${indicadorTopo.cor};">${indicadorTopo.label}</span>
                    </div>

                    ${stageHtml}

                    <span class="dot-node-label">${nomeExibicao}</span>
                    ${condutaBadgeMatriz}
                </button>
            `;
        }).join("");

        const escopoLbl = complexoSelecionadoMapa === "TODOS"
            ? "HB + HCM + UNIDADES EXTERNAS"
            : complexoSelecionadoMapa;

        const mapSubModos = {
            AMBOS: "RADAR DUPLO: OCUPAÇÃO × CRITICIDADE (PAC/COLAB)",
            CRITICIDADE: "FOCO: CRITICIDADE ASSISTENCIAL (PAC/COLAB)",
            OCUPACAO: "FOCO: OCUPAÇÃO DE LEITOS (%)",
            CRITICIDADE_75: "DESTAQUE: UNIDADES COM OCUPAÇÃO ACIMA DE 75%"
        };

        container.innerHTML = `
            <div class="matriz-board-card">
                <div class="matriz-board-header">
                    <div>
                        <span class="matriz-board-kicker">${escopoLbl} • ${mapSubModos[focoMetricaMapa] || mapSubModos.AMBOS}</span>
                        <h3 class="matriz-board-title">Matriz de Criticidade Assistencial (${todasUnidades.length} centros de custo)</h3>
                    </div>
                </div>

                <div class="matriz-dots-grid">
                    ${nodesHtml}
                </div>
            </div>
        `;
    }

    /* =========================================================================
       MODO 1: ESTRUTURA POR ANDAR E BLOCO
       ========================================================================= */
    function renderizarPredioMapa(complexosFiltrados) {
        const container = document.getElementById("mapa-predios-container");
        if (!container || !mapaAssistencialData) return;

        const termo = (document.getElementById("mapa-filtro-busca")?.value || "").toLowerCase().trim();
        const isGestor = (PERFIL_LOGADO === "GESTOR");
        unidadesMapaIndex.clear();

        if (!complexosFiltrados.length) {
            container.innerHTML = _mensagemVazioFiltroMapa();
            return;
        }

        const htmlComplexos = complexosFiltrados.map(comp => {
            const andaresHtml = (comp.andares || []).map(andar => {
                const blocosHtml = (andar.blocos || []).map(bloco => {
                    const unidadesFiltradas = (bloco.unidades || []).filter(u => {
                        const avaliacao = avaliarIndicadoresUnidade(u);
                        return _unidadePassaFiltros(u, avaliacao, termo);
                    });
                    if (!unidadesFiltradas.length) return "";

                    const cardsHtml = unidadesFiltradas.map(u => {
                        const avaliacao = avaliarIndicadoresUnidade(u);
                        const il = avaliacao.indiceLeitos;
                        const rp = avaliacao.riscoPac;
                        const oc = avaliacao.ocupacao;
                        unidadesMapaIndex.set(u.nome_unidade, { ...u, avaliacao });

                        const ca = u.conduta_assistencial;
                        const condutaStrip = ca
                            ? `<div class="room-conduta-badge" title="${ca.resumo_completo}">✓ Conduta Aplicada: <strong>${ca.conduta_label}</strong></div>`
                            : "";

                        if (isGestor) {
                            const badgeGestor = u.programado
                                ? `${il.valorFmt} leitos/col • ${il.label}`
                                : "Pendente";
                            const leitosOpTxt = u.programado ? `${u.leitos_operacionais}` : "--";
                            const colabTxt = u.programado ? `${u.qtd_efetivos}` : "--";
                            const leitosColTxt = u.programado ? `${il.valorFmt}` : "--";

                            return `
                                <div class="unidade-room-card risco-${il.codigo}" onclick="abrirDetalheUnidadeMapa('${u.nome_unidade.replace(/'/g, "\\'")}')">
                                    <div class="room-top-line">
                                        <div class="room-name">${u.nome_unidade}</div>
                                        <span class="room-badge ${il.badgeCls}">${badgeGestor}</span>
                                    </div>
                                    ${condutaStrip}
                                    <div class="room-metrics-grid">
                                        <div class="room-metric-cell">
                                            <span>Leitos Op.</span>
                                            <strong>${leitosOpTxt}</strong>
                                        </div>
                                        <div class="room-metric-cell">
                                            <span>Equipe Efet.</span>
                                            <strong>${colabTxt}</strong>
                                        </div>
                                        <div class="room-metric-cell">
                                            <span>Leitos/Colab</span>
                                            <strong>${leitosColTxt}</strong>
                                        </div>
                                    </div>
                                    ${u.programado ? `<div class="room-progress-bar"><div class="room-progress-fill" style="width:${il.pctAltura}%; background:${il.cor};"></div></div>` : ""}
                                </div>
                            `;
                        }

                        const isModoOcup = (focoMetricaMapa === "OCUPACAO" || focoMetricaMapa === "CRITICIDADE_75");
                        const indicadorAtivo = isModoOcup ? oc : rp;
                        const barPct = u.programado
                            ? (focoMetricaMapa === "CRITICIDADE" ? rp.pctAltura : Math.min(100, Math.round(u.taxa_ocupacao)))
                            : 0;
                        const barColor = (focoMetricaMapa === "CRITICIDADE") ? rp.cor : oc.cor;

                        let badgeTxt = "Pendente";
                        if (u.programado) {
                            if (focoMetricaMapa === "CRITICIDADE") {
                                badgeTxt = `${rp.scoreFmt} pac/col • ${rp.label}`;
                            } else if (isModoOcup) {
                                badgeTxt = `${u.taxa_ocupacao}% • ${oc.label}`;
                            } else {
                                badgeTxt = `${u.taxa_ocupacao}% • ${rp.label}`;
                            }
                        }

                        const leitosTxt = u.programado ? `${u.pacientes_internados}/${u.leitos_operacionais}` : `${u.pacientes_internados}/--`;
                        const colabTxt = u.programado ? `${u.qtd_efetivos}` : "--";
                        const ratioTxt = u.programado ? `${u.pacientes_por_colaborador}` : "--";

                        return `
                            <div class="unidade-room-card risco-${indicadorAtivo.codigo}" onclick="abrirDetalheUnidadeMapa('${u.nome_unidade.replace(/'/g, "\\'")}')">
                                <div class="room-top-line">
                                    <div class="room-name">${u.nome_unidade}</div>
                                    <span class="room-badge ${indicadorAtivo.badgeCls}">${badgeTxt}</span>
                                </div>
                                ${condutaStrip}
                                <div class="room-metrics-grid">
                                    <div class="room-metric-cell">
                                        <span>Intern/Leit</span>
                                        <strong>${leitosTxt}</strong>
                                    </div>
                                    <div class="room-metric-cell">
                                        <span>Equipe Efet.</span>
                                        <strong>${colabTxt}</strong>
                                    </div>
                                    <div class="room-metric-cell">
                                        <span>Pac/Colab</span>
                                        <strong>${ratioTxt}</strong>
                                    </div>
                                </div>
                                ${u.programado ? `<div class="room-progress-bar"><div class="room-progress-fill" style="width:${barPct}%; background:${barColor};"></div></div>` : ""}
                            </div>
                        `;
                    }).join("");

                    return `
                        <div class="predio-bloco-box">
                            <div class="bloco-header-bar bl-${bloco.bloco_cod}">${bloco.bloco_label}</div>
                            <div class="bloco-unidades-list">${cardsHtml}</div>
                        </div>
                    `;
                }).filter(Boolean).join("");

                if (!blocosHtml) return "";

                const andarExtraCls = andar.andar_cod === "TERREO"
                    ? "is-terreo"
                    : (andar.andar_cod === "SUBSOLO" ? "is-subsolo" : "");

                const totalSubAndar = isGestor
                    ? `${(andar.blocos || []).reduce((acc, b) => acc + (b.unidades || []).filter(u => _unidadePassaFiltros(u, avaliarIndicadoresUnidade(u), termo)).length, 0)} unid.`
                    : `${(andar.blocos || []).reduce((acc, b) => acc + (b.unidades || []).filter(u => _unidadePassaFiltros(u, avaliarIndicadoresUnidade(u), termo)).reduce((s, u) => s + (u.pacientes_internados || 0), 0), 0)} pac.`;

                return `
                    <div class="predio-andar-row">
                        <div class="andar-badge-col ${andarExtraCls}">
                            <div class="andar-badge-num">${andar.andar_label}</div>
                            <div class="andar-badge-sub">${totalSubAndar}</div>
                        </div>
                        <div class="andar-blocos-grid">${blocosHtml}</div>
                    </div>
                `;
            }).filter(Boolean).join("");

            if (!andaresHtml) return "";

            return `
                <div class="predio-wrapper">
                    <div class="predio-roof-banner">
                        <div class="predio-roof-cross">+</div>
                        <div>
                            <div class="predio-roof-title">${comp.complexo_label}</div>
                            <div class="predio-roof-sub">Programação Assistencial • ${mapaAssistencialData.data_br} (${mapaAssistencialData.turno})</div>
                        </div>
                    </div>
                    <div class="predio-andares-stack">${andaresHtml}</div>
                </div>
            `;
        }).filter(Boolean).join("");

        container.innerHTML = htmlComplexos || _mensagemVazioFiltroMapa();
    }

    function abrirDetalheUnidadeMapa(nomeUnidade) {
        const u = unidadesMapaIndex.get(nomeUnidade);
        if (!u) return;

        unidadeModalAtual = u;
        const isGestor = (PERFIL_LOGADO === "GESTOR");
        const av = u.avaliacao || avaliarIndicadoresUnidade(u);
        const il = av.indiceLeitos;
        const rp = av.riscoPac;
        const ca = u.conduta_assistencial;

        document.getElementById("mu-titulo").innerText = u.nome_unidade;
        document.getElementById("mu-subtitulo").innerText =
            `${u.bloco_label} • ${mapaAssistencialData.data_br} (${mapaAssistencialData.turno})`;

        const condutaBoxHtml = ca
            ? `<div style="margin-top:12px; background:#eff6ff; border:1.5px solid #93c5fd; border-radius:12px; padding:12px 14px; font-size:0.83rem; color:#1e3a8a; line-height:1.5;">
                   <div style="font-size:0.72rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#1d4ed8; margin-bottom:4px;">
                       ✓ Conduta Aplicada
                   </div>
                   <div><strong>Ocorrência:</strong> ${(ca.ocorrencias_lista || []).join(" + ")}</div>
                   <div><strong>Conduta:</strong> ${ca.resumo_completo}</div>
                   <div style="font-size:0.74rem; color:#475569; margin-top:4px;">Registrado por ${ca.registrado_por} em ${ca.atualizado_em}</div>
               </div>`
            : "";

        const body = document.getElementById("mu-conteudo");
        if (!u.programado) {
            body.innerHTML = `
                <div style="background:#fffbeb; border:1px solid #fde68a; border-radius:12px; padding:16px; color:#92400e; font-size:0.86rem; line-height:1.5;">
                    <strong>Programação Assistencial ainda não lançada para este turno.</strong>
                    ${isGestor ? "" : `<br>Pacientes internados no Censo MV atual: <strong>${u.internados_censo_atual}</strong>.`}
                </div>
                ${condutaBoxHtml}
            `;
        } else {
            const remsHtml = (u.remanejamentos && u.remanejamentos.length)
                ? u.remanejamentos.map(r => `
                    <div style="display:flex; justify-content:space-between; align-items:center; padding:7px 10px; border-radius:8px; background:#f8fafc; border:1px solid #e2e8f0; font-size:0.8rem;">
                        <span><strong>${r.tipo === "EMPRESTIMO" ? "Emprestou para" : "Recebeu de"}:</strong> ${r.unidade_contraparte}</span>
                        <span class="status-pill ${r.tipo === "EMPRESTIMO" ? "pill-pendente" : "pill-analisada"}">${r.quantidade} colab.</span>
                    </div>
                `).join("")
                : '<div style="font-size:0.8rem; color:#64748b;">Sem remanejamentos registrados neste turno.</div>';

            const badgeTopoModal = isGestor
                ? `<span class="room-badge ${il.badgeCls}" style="font-size:0.74rem; padding:4px 10px;">${il.label.toUpperCase()} (${il.valorFmt} leitos/colab)</span>`
                : `<span class="room-badge ${rp.badgeCls}" style="font-size:0.74rem; padding:4px 10px;">${rp.label.toUpperCase()} (${u.pacientes_por_colaborador} pac/colab)</span>`;

            const gridMetricasModal = isGestor
                ? `
                    <div class="detalhe-grid" style="margin-bottom:14px;">
                        <div class="detalhe-item"><div class="detalhe-item-label">Leitos Físicos / Bloq.</div><div class="detalhe-item-val">${u.leitos_fisicos} / ${u.leitos_bloqueados}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Leitos Operac. / Vagos</div><div class="detalhe-item-val">${u.leitos_operacionais} / ${u.leitos_vagos}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Equipe Prog. → Efetiva</div><div class="detalhe-item-val">${u.qtd_programados} → ${u.qtd_efetivos}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Índice Leitos / Colab</div><div class="detalhe-item-val">${il.valorFmt} (${il.label})</div></div>
                    </div>
                `
                : `
                    <div class="detalhe-grid" style="margin-bottom:14px;">
                        <div class="detalhe-item"><div class="detalhe-item-label">Pacientes Internados</div><div class="detalhe-item-val">${u.pacientes_internados}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Taxa de Ocupação</div><div class="detalhe-item-val">${u.taxa_ocupacao}%</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Leitos Físicos / Bloq.</div><div class="detalhe-item-val">${u.leitos_fisicos} / ${u.leitos_bloqueados}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Leitos Operac. / Vagos</div><div class="detalhe-item-val">${u.leitos_operacionais} / ${u.leitos_vagos}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Equipe Prog. → Efetiva</div><div class="detalhe-item-val">${u.qtd_programados} → ${u.qtd_efetivos}</div></div>
                        <div class="detalhe-item"><div class="detalhe-item-label">Pac/Colab • Leitos/Colab</div><div class="detalhe-item-val">${u.pacientes_por_colaborador} • ${il.valorFmt} (${il.label})</div></div>
                    </div>
                `;

            body.innerHTML = `
                <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:12px;">
                    <span style="font-size:0.8rem; color:#475569;">Lançado por <strong>${u.gestor_nome}</strong> em ${u.atualizado_em}</span>
                    ${badgeTopoModal}
                </div>

                ${gridMetricasModal}

                <div style="margin-bottom:12px;">
                    <div style="font-size:0.78rem; font-weight:800; color:#334155; margin-bottom:6px; text-transform:uppercase;">Remanejamentos no Turno</div>
                    <div style="display:flex; flex-direction:column; gap:6px;">${remsHtml}</div>
                </div>

                ${u.observacao ? `<div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:10px; padding:10px 12px; font-size:0.82rem; color:#334155;"><strong>Observação do Gestor:</strong> ${u.observacao}</div>` : ""}

                ${condutaBoxHtml}
            `;
        }

        document.getElementById("modal-detalhe-unidade-mapa").style.display = "flex";
    }

    function fecharModalUnidadeMapa() {
        document.getElementById("modal-detalhe-unidade-mapa").style.display = "none";
    }

    /* =========================================================================
       MODAL REGISTRO DE OCORRÊNCIA & CONDUTA APLICADA (CATÁLOGO DO BANCO - ROOT)
       ========================================================================= */
    async function abrirModalRegistroOcorrenciaMapa() {
        if (PERFIL_LOGADO !== "ROOT" || !unidadeModalAtual || !mapaAssistencialData) return;

        document.getElementById("form-registro-ocorrencia-mapa").reset();
        document.getElementById("ro-subtitulo").innerText =
            `${unidadeModalAtual.nome_unidade} • ${mapaAssistencialData.data_br} (${mapaAssistencialData.turno})`;

        if (!mapaAssistencialData.condutas_catalogo || !mapaAssistencialData.condutas_catalogo.length) {
            try {
                const res = await fetch("/api/root/configuracao-global/condutas", { cache: "no-store" });
                const d = await res.json();
                if (d.sucesso && d.condutas) {
                    mapaAssistencialData.condutas_catalogo = d.condutas;
                }
            } catch (_) {}
        }

        const ca = unidadeModalAtual.conduta_assistencial;
        let setoresPreSelecionados = [];
        let textoOutrosPrevio = "";

        if (ca) {
            document.getElementById("ro-chk-ausencia").checked = Boolean(ca.ocorrencia_ausencia);
            document.getElementById("ro-chk-cancelamento").checked = Boolean(ca.ocorrencia_cancelamento_emprestimo);

            if (ca.conduta_detalhe && ca.conduta_detalhe.startsWith("Origem:")) {
                const limpo = ca.conduta_detalhe.replace(/^Origem:\s*/i, "");
                setoresPreSelecionados = limpo.split(",").map(s => s.trim()).filter(Boolean);
            } else if (ca.conduta_detalhe) {
                textoOutrosPrevio = ca.conduta_detalhe;
            }
        }

        renderizarOpcoesCondutasRO(ca?.conduta_tipo || "", setoresPreSelecionados, textoOutrosPrevio);
        document.getElementById("modal-registro-ocorrencia-mapa").style.display = "flex";
    }

    function fecharModalRegistroOcorrenciaMapa() {
        const modal = document.getElementById("modal-registro-ocorrencia-mapa");
        if (modal) modal.style.display = "none";
    }

    function renderizarOpcoesCondutasRO(condutaSelecionada = "", setoresPreSelecionados = [], textoOutrosPrevio = "") {
        const container = document.getElementById("ro-lista-condutas-dinamica");
        if (!container) return;

        const catalogo = mapaAssistencialData?.condutas_catalogo || [];
        if (!catalogo.length) {
            container.innerHTML = '<div style="font-size:0.82rem; color:#64748b;">Nenhuma conduta cadastrada na Configuração Global.</div>';
            return;
        }

        container.innerHTML = catalogo.map(item => {
            const checked = condutaSelecionada === item.codigo ? "checked" : "";
            let extraHtml = "";

            if (item.tipo_complemento === "SETORES_ORIGEM") {
                extraHtml = `
                    <div id="ro-box-setores-origem" style="display:none; margin:4px 0 4px 22px; padding:12px; border-radius:11px; background:#eff6ff; border:1.5px solid #93c5fd;">
                        <label style="display:block; font-size:0.78rem; font-weight:800; color:#1e3a8a; margin-bottom:6px;">
                            Selecione o(s) setor(es) de origem *
                        </label>
                        <input
                            type="text"
                            id="ro-filtro-setor-origem"
                            class="input-control"
                            style="padding:6px 10px; font-size:0.79rem; margin-bottom:8px;"
                            placeholder="Filtrar setor de origem..."
                            oninput="filtrarListaSetoresOrigemRO()"
                        >
                        <div id="ro-lista-setores-origem" style="max-height:150px; overflow-y:auto; display:flex; flex-direction:column; gap:5px; background:#ffffff; border:1px solid #cbd5e1; border-radius:9px; padding:8px;"></div>
                    </div>
                `;
            } else if (item.tipo_complemento === "TEXTO_LIVRE") {
                extraHtml = `
                    <div id="ro-box-outros" style="display:none; margin:4px 0 0 22px;">
                        <textarea
                            id="ro-txt-outros"
                            class="textarea-control"
                            style="min-height:74px;"
                            placeholder="Descreva a conduta aplicada..."
                        >${textoOutrosPrevio}</textarea>
                    </div>
                `;
            }

            return `
                <label class="ro-radio-row">
                    <input type="radio" name="ro_conduta" value="${item.codigo}" data-complemento="${item.tipo_complemento}" ${checked} onchange="aoMudarCondutaMapa()">
                    <span>${item.nome}</span>
                </label>
                ${extraHtml}
            `;
        }).join("");

        popularListaSetoresOrigemRO(setoresPreSelecionados);
        aoMudarCondutaMapa();
    }

    function popularListaSetoresOrigemRO(selecionados = []) {
        const container = document.getElementById("ro-lista-setores-origem");
        if (!container) return;

        const nomesTodos = (mapaAssistencialData?.todas_unidades_nomes || Array.from(unidadesMapaIndex.keys()))
            .filter(nome => nome !== unidadeModalAtual?.nome_unidade)
            .sort((a, b) => a.localeCompare(b));

        const setSel = new Set(selecionados);
        container.innerHTML = nomesTodos.map(nome => `
            <label class="ro-setor-item" data-texto="${nome.toLowerCase()}" style="display:flex; align-items:center; gap:8px; padding:5px 7px; border-radius:7px; font-size:0.79rem; font-weight:600; color:#1e293b; cursor:pointer;">
                <input type="checkbox" name="ro_setores_origem" value="${nome}" ${setSel.has(nome) ? "checked" : ""}>
                <span>${nome}</span>
            </label>
        `).join("");
    }

    function filtrarListaSetoresOrigemRO() {
        const termo = (document.getElementById("ro-filtro-setor-origem")?.value || "").toLowerCase().trim();
        document.querySelectorAll("#ro-lista-setores-origem .ro-setor-item").forEach(el => {
            el.style.display = el.dataset.texto.includes(termo) ? "flex" : "none";
        });
    }

    function aoMudarCondutaMapa() {
        const radioMarcado = document.querySelector('input[name="ro_conduta"]:checked');
        const tipoComp = radioMarcado?.getAttribute("data-complemento") || "NENHUM";

        const boxSetores = document.getElementById("ro-box-setores-origem");
        const boxOutros = document.getElementById("ro-box-outros");
        if (boxSetores) boxSetores.style.display = (tipoComp === "SETORES_ORIGEM") ? "block" : "none";
        if (boxOutros) boxOutros.style.display = (tipoComp === "TEXTO_LIVRE") ? "block" : "none";
    }

    async function salvarRegistroOcorrenciaMapa(e) {
        e.preventDefault();
        if (PERFIL_LOGADO !== "ROOT" || !unidadeModalAtual || !mapaAssistencialData) return;

        const ocorrAusencia = document.getElementById("ro-chk-ausencia").checked;
        const ocorrCancelamento = document.getElementById("ro-chk-cancelamento").checked;
        const radioMarcado = document.querySelector('input[name="ro_conduta"]:checked');
        const condutaTipo = radioMarcado?.value || "";
        const tipoComp = radioMarcado?.getAttribute("data-complemento") || "NENHUM";

        if (!ocorrAusencia && !ocorrCancelamento) {
            mostrarToast("Marque pelo menos uma ocorrência (Ausência ou Cancelamento de empréstimo).", true);
            return;
        }
        if (!condutaTipo) {
            mostrarToast("Selecione uma conduta antes de salvar.", true);
            return;
        }

        const setoresOrigem = Array.from(document.querySelectorAll('input[name="ro_setores_origem"]:checked'))
            .map(cb => cb.value);
        const outrosTexto = (document.getElementById("ro-txt-outros")?.value || "").trim();

        if (tipoComp === "SETORES_ORIGEM" && !setoresOrigem.length) {
            mostrarToast("Selecione pelo menos um setor de origem.", true);
            return;
        }
        if (tipoComp === "TEXTO_LIVRE" && outrosTexto.length < 3) {
            mostrarToast("Descreva a conduta aplicada no campo aberto.", true);
            return;
        }

        const btn = document.getElementById("btn-salvar-ro-mapa");
        btn.disabled = true;
        btn.innerText = "Salvando...";

        try {
            const res = await fetch("/api/root/mapa-assistencial/ocorrencia-conduta", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    nome_unidade: unidadeModalAtual.nome_unidade,
                    data_programacao: mapaAssistencialData.data_iso,
                    turno: mapaAssistencialData.turno,
                    ocorrencia_ausencia: ocorrAusencia,
                    ocorrencia_cancelamento_emprestimo: ocorrCancelamento,
                    conduta_tipo: condutaTipo,
                    setores_origem: setoresOrigem,
                    outros_texto: outrosTexto,
                }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                const nomeUnidadeSalva = unidadeModalAtual.nome_unidade;
                fecharModalRegistroOcorrenciaMapa();
                await carregarMapaAssistencial();
                abrirDetalheUnidadeMapa(nomeUnidadeSalva);
            }
        } catch (err) {
            mostrarToast("Erro ao salvar registro de ocorrência.", true);
        } finally {
            btn.disabled = false;
            btn.innerText = "Salvar Conduta";
        }
    }
</script>
```

### Arquivo: `app/views/html/primeiro_acesso.html`
```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Primeiro Acesso | FUNFARME</title>
    <style>
        :root {
            --funfarme-blue: #1e3a8a;
            --funfarme-blue-dark: #172554;
            --funfarme-blue-hover: #1d4ed8;
            --accent: #0284c7;
            --text-main: #0f172a;
            --text-muted: #64748b;
            --border-color: #cbd5e1;
        }

        * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }

        body {
            background: linear-gradient(145deg, #1e3a8a 0%, #172554 100%);
            background-image:
                radial-gradient(circle at 20% 15%, rgba(56, 189, 248, 0.16), transparent 45%),
                radial-gradient(circle at 85% 85%, rgba(2, 132, 199, 0.18), transparent 45%),
                linear-gradient(145deg, #1e3a8a 0%, #172554 100%);
            color: var(--text-main);
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            padding: 20px;
        }

        .wrapper {
            width: 100%;
            max-width: 400px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }

        .logo-top {
            height: 120px;
            width: auto;
            object-fit: contain;
            margin-bottom: 22px;
            filter: drop-shadow(0 4px 12px rgba(0, 0, 0, 0.25));
        }

        .card {
            width: 100%;
            background: rgba(255, 255, 255, 0.96);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.35);
            border-radius: 20px;
            padding: 32px 28px;
            box-shadow: 0 22px 45px rgba(2, 6, 23, 0.38);
        }

        .card-header {
            text-align: center;
            margin-bottom: 24px;
        }

        .icon-badge {
            width: 46px;
            height: 46px;
            border-radius: 14px;
            background: linear-gradient(135deg, #1e3a8a, #0284c7);
            color: #ffffff;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 12px auto;
            box-shadow: 0 6px 16px rgba(30, 58, 138, 0.25);
        }

        .card-header h1 {
            font-size: 1.25rem;
            font-weight: 800;
            color: var(--funfarme-blue);
            letter-spacing: -0.3px;
        }

        .card-header p {
            font-size: 0.82rem;
            color: var(--text-muted);
            margin-top: 4px;
        }

        .form-group {
            margin-bottom: 14px;
        }

        .form-group label {
            display: block;
            font-size: 0.78rem;
            font-weight: 700;
            color: #334155;
            margin-bottom: 5px;
        }

        .input-wrap {
            position: relative;
            display: flex;
            align-items: center;
        }

        .form-group input {
            width: 100%;
            padding: 11px 14px;
            border-radius: 10px;
            border: 1px solid var(--border-color);
            background: #ffffff;
            color: var(--text-main);
            font-size: 0.9rem;
            outline: none;
            transition: all 0.2s ease;
        }

        .form-group input:focus {
            border-color: var(--funfarme-blue);
            box-shadow: 0 0 0 3px rgba(30, 58, 138, 0.14);
        }

        .input-codigo {
            font-family: monospace;
            font-size: 1rem !important;
            font-weight: 800;
            letter-spacing: 2.5px;
            text-transform: uppercase;
            color: var(--funfarme-blue) !important;
            background: #f8fafc !important;
        }

        .toggle-pass {
            position: absolute;
            right: 12px;
            background: none;
            border: none;
            color: var(--text-muted);
            cursor: pointer;
            display: flex;
            align-items: center;
            padding: 2px;
        }
        .toggle-pass:hover { color: var(--funfarme-blue); }

        .btn-submit {
            width: 100%;
            padding: 12px;
            margin-top: 8px;
            border: none;
            border-radius: 10px;
            background: linear-gradient(135deg, #1e3a8a, #1d4ed8);
            color: #ffffff;
            font-size: 0.92rem;
            font-weight: 700;
            cursor: pointer;
            box-shadow: 0 6px 18px rgba(30, 58, 138, 0.28);
            transition: transform 0.15s ease, box-shadow 0.2s ease;
        }

        .btn-submit:hover {
            transform: translateY(-1px);
            box-shadow: 0 8px 22px rgba(30, 58, 138, 0.35);
        }

        .btn-submit:disabled {
            opacity: 0.65;
            cursor: not-allowed;
            transform: none;
        }

        .alert {
            margin-top: 14px;
            padding: 10px 12px;
            border-radius: 10px;
            font-size: 0.8rem;
            font-weight: 600;
            text-align: center;
            display: none;
        }
        .alert-danger { background: #fef2f2; color: #dc2626; border: 1px solid #fecaca; }
        .alert-success { background: #ecfdf5; color: #059669; border: 1px solid #a7f3d0; }

        .footer-link {
            text-align: center;
            margin-top: 18px;
            padding-top: 14px;
            border-top: 1px solid #e2e8f0;
            font-size: 0.8rem;
            color: var(--text-muted);
        }

        .footer-link a {
            color: var(--funfarme-blue);
            font-weight: 700;
            text-decoration: none;
        }
        .footer-link a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <div class="wrapper">
        <img
            src="{{ url_for('static', filename='img/Logo_funfarme.png') }}"
            onerror="this.onerror=null; this.src='../img/Logo_funfarme.png';"
            alt="FUNFARME"
            class="logo-top"
        >

        <div class="card">
            <div class="card-header">
                <div class="icon-badge">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.778 7.778 5.5 5.5 0 0 1 7.777-7.777zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4"></path>
                    </svg>
                </div>
                <h1>Primeiro Acesso</h1>
                <p>Valide seu convite e crie sua senha</p>
            </div>

            <form id="form-primeiro-acesso">
                <div class="form-group">
                    <label for="codigo_convite">Código do Convite</label>
                    <input type="text" id="codigo_convite" class="input-codigo" required maxlength="16" placeholder="A1B2C3D4" autocomplete="off">
                </div>

                <div class="form-group">
                    <label for="cpf">CPF</label>
                    <input type="text" id="cpf" inputmode="numeric" required maxlength="14" placeholder="000.000.000-00">
                </div>

                <div class="form-group">
                    <label for="senha">Nova Senha</label>
                    <div class="input-wrap">
                        <input type="password" id="senha" required minlength="6" placeholder="Mínimo 6 caracteres" autocomplete="new-password">
                        <button type="button" class="toggle-pass" onclick="alternarVisibilidade('senha')" title="Mostrar/Ocultar">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                                <circle cx="12" cy="12" r="3"></circle>
                            </svg>
                        </button>
                    </div>
                </div>

                <div class="form-group">
                    <label for="confirmar_senha">Confirmar Senha</label>
                    <div class="input-wrap">
                        <input type="password" id="confirmar_senha" required minlength="6" placeholder="Repita a senha" autocomplete="new-password">
                        <button type="button" class="toggle-pass" onclick="alternarVisibilidade('confirmar_senha')" title="Mostrar/Ocultar">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                                <circle cx="12" cy="12" r="3"></circle>
                            </svg>
                        </button>
                    </div>
                </div>

                <button type="submit" class="btn-submit" id="btn-ativar">Ativar Acesso</button>
            </form>

            <div id="alert-box" class="alert"></div>

            <div class="footer-link">
                Já tem acesso? <a href="/login">Entrar</a>
            </div>
        </div>
    </div>

    <script>
        const params = new URLSearchParams(window.location.search);
        const codigoUrl = params.get("codigo");
        if (codigoUrl) {
            document.getElementById("codigo_convite").value = codigoUrl.trim().toUpperCase();
        }

        function alternarVisibilidade(idCampo) {
            const input = document.getElementById(idCampo);
            input.type = input.type === "password" ? "text" : "password";
        }

        document.getElementById("cpf").addEventListener("input", (e) => {
            let v = e.target.value.replace(/\D/g, "").slice(0, 11);
            v = v.replace(/(\d{3})(\d)/, "$1.$2");
            v = v.replace(/(\d{3})(\d)/, "$1.$2");
            v = v.replace(/(\d{3})(\d{1,2})$/, "$1-$2");
            e.target.value = v;
        });

        function exibirAlerta(msg, sucesso = false) {
            const box = document.getElementById("alert-box");
            box.className = sucesso ? "alert alert-success" : "alert alert-danger";
            box.innerText = msg;
            box.style.display = "block";
        }

        document.getElementById("form-primeiro-acesso").addEventListener("submit", async (e) => {
            e.preventDefault();
            const btn = document.getElementById("btn-ativar");
            if (btn.disabled) return;

            const codigo_convite = document.getElementById("codigo_convite").value.trim().toUpperCase();
            const cpf = document.getElementById("cpf").value.replace(/\D/g, "");
            const senha = document.getElementById("senha").value;
            const confirmar_senha = document.getElementById("confirmar_senha").value;

            document.getElementById("alert-box").style.display = "none";

            if (cpf.length !== 11) {
                exibirAlerta("CPF inválido.");
                return;
            }
            if (senha.length < 6) {
                exibirAlerta("Senha mínima de 6 caracteres.");
                return;
            }
            if (senha !== confirmar_senha) {
                exibirAlerta("As senhas não conferem.");
                return;
            }

            btn.disabled = true;
            btn.innerText = "Ativando...";

            try {
                const res = await fetch("/api/primeiro-acesso", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ codigo_convite, cpf, senha })
                });

                const data = await res.json();

                if (res.ok && data.sucesso) {
                    exibirAlerta("Acesso ativado! Redirecionando...", true);
                    setTimeout(() => { window.location.href = "/login"; }, 1400);
                } else {
                    exibirAlerta(data.mensagem || "Código ou CPF inválido.");
                    btn.disabled = false;
                    btn.innerText = "Ativar Acesso";
                }
            } catch (err) {
                exibirAlerta("Erro ao conectar com o servidor.");
                btn.disabled = false;
                btn.innerText = "Ativar Acesso";
            }
        });
    </script>
</body>
</html>
```

### Arquivo: `app/views/html/programacao_assistencial.html`
```html
<section id="aba-programacao" class="tab-content">
    <div class="prog-wrapper">

        <div id="view-prog-gerar" class="prog-card-main">
            <div class="prog-header">
                <div class="prog-header-left">
                    <div class="prog-header-icon">
                        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="3" width="18" height="18" rx="3"></rect>
                            <path d="M12 8v8"></path>
                            <path d="M8 12h8"></path>
                        </svg>
                    </div>
                    <div>
                        <h2 class="prog-title">Programação Assistencial</h2>
                        <p class="prog-subtitle">Dimensionamento, leitos e cobertura por turno</p>
                    </div>
                </div>

                <div class="prog-header-actions">
                    <span id="prog-censo-sync-badge" class="prog-sync-pill" title="Atualizado via planilha MV a cada 30 min">
                        <span class="prog-sync-dot"></span>
                        <span id="lbl-prog-censo-sync">Censo: carregando...</span>
                    </span>

                    <button type="button" class="btn btn-outline" onclick="alternarVisaoProgramacao('CONSULTAR')">
                        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                            <circle cx="11" cy="11" r="8"></circle>
                            <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
                        </svg>
                        <span>Consultar Relatórios</span>
                    </button>
                </div>
            </div>

            <div class="prog-progress-wrap">
                <div class="prog-progress-top">
                    <span class="prog-progress-label" id="lbl-prog-step-titulo">Etapa 1 de 4 • Unidade e Turno</span>
                    <span class="prog-progress-badge" id="lbl-prog-step-pct">25% concluído</span>
                </div>
                <div class="prog-progress-track">
                    <div class="prog-progress-fill" id="barra-prog-step-fill" style="width: 25%;"></div>
                </div>
            </div>

            <div id="prog-banner-edicao" class="prog-edit-banner" style="display:none;">
                <span id="lbl-prog-banner-edicao">Relatório existente carregado. Salvar irá atualizar este turno.</span>
            </div>

            <div id="prog-step-1" class="prog-step-pane active">
                <div class="prog-section">
                    <div class="prog-section-title">Unidade, data e turno</div>

                    <div class="prog-grid-step1">
                        <div class="prog-field prog-field-unidade">
                            <label for="prog-select-unidade">Unidade *</label>
                            <input
                                type="text"
                                id="prog-filtro-unidade"
                                class="prog-input-pill"
                                style="margin-bottom: 6px; font-size: 0.82rem; padding: 7px 14px;"
                                placeholder="Filtrar unidade..."
                                oninput="filtrarSelectUnidadesProg()"
                            >
                            <select id="prog-select-unidade" class="prog-input-pill" onchange="limparErroCampo(this); carregarContextoProgramacao()"></select>
                        </div>

                        <div class="prog-field">
                            <label for="prog-data">Data *</label>
                            <input type="date" id="prog-data" class="prog-input-pill" onchange="limparErroCampo(this); carregarContextoProgramacao()">
                        </div>

                        <div class="prog-field">
                            <label>Turno *</label>
                            <div id="prog-turno-group" class="prog-turno-switch" role="group" aria-label="Selecionar Turno">
                                <button type="button" id="btn-turno-pendente" class="prog-turno-btn active" onclick="selecionarTurnoProgramacao('')">
                                    Selecione
                                </button>
                                <button type="button" id="btn-turno-diurno" class="prog-turno-btn" onclick="selecionarTurnoProgramacao('DIURNO')">
                                    Diurno
                                </button>
                                <button type="button" id="btn-turno-noturno" class="prog-turno-btn" onclick="selecionarTurnoProgramacao('NOTURNO')">
                                    Noturno
                                </button>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="prog-footer-actions">
                    <button type="button" class="btn btn-primary" onclick="avancarStepProgramacao(1)">
                        Próximo →
                    </button>
                </div>
            </div>

            <div id="prog-step-2" class="prog-step-pane" style="display:none;">
                <div class="prog-section" style="display:flex; flex-direction:column; gap:18px;">
                    <div class="prog-section-title" style="margin-bottom:0;">Equipe e leitos</div>

                    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:16px 18px;">
                        <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:14px;">
                            <div style="display:flex; align-items:center; gap:8px; font-size:0.88rem; font-weight:800; color:#0f172a;">
                                <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                    <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                                    <circle cx="9" cy="7" r="4"></circle>
                                    <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                                    <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
                                </svg>
                                <span>Composição da equipe</span>
                            </div>
                            <span style="font-size:0.76rem; font-weight:800; color:#059669; background:#ecfdf5; border:1px solid #a7f3d0; padding:4px 11px; border-radius:999px;">
                                Total Aux/Téc: <strong id="lbl-total-aux-step2">0</strong>
                            </span>
                        </div>

                        <div class="prog-grid-2-step2" style="margin-bottom:12px;">
                            <div class="prog-field">
                                <label for="prog-busca-enfermeiro">Enfermeiro(a) — Crachá ou nome *</label>
                                <div class="prog-autocomplete-wrap">
                                    <input
                                        type="text"
                                        id="prog-busca-enfermeiro"
                                        class="prog-input-pill"
                                        placeholder="Digite crachá ou nome..."
                                        autocomplete="off"
                                        oninput="limparErroCampo(this); buscarEnfermeiroProgDebounced()"
                                    >
                                    <div id="prog-resultados-enfermeiro" class="prog-autocomplete-results"></div>
                                </div>
                                <div id="prog-lista-enfermeiros" class="prog-chips-list"></div>
                            </div>

                            <div class="prog-field">
                                <label for="prog-aux-12h">Aux/Téc. Enfermagem — Plantão 12h *</label>
                                <input
                                    type="number"
                                    id="prog-aux-12h"
                                    class="prog-input-pill"
                                    min="0"
                                    step="1"
                                    placeholder="Ex: 5"
                                    oninput="limparErroCampo(this); atualizarTotalAuxiliaresStep2()"
                                >
                            </div>
                        </div>

                        <div class="prog-grid-2-step2">
                            <div class="prog-field">
                                <label for="prog-aux-6h-manha">Aux/Téc. Enfermagem — 6h Manhã</label>
                                <input
                                    type="number"
                                    id="prog-aux-6h-manha"
                                    class="prog-input-pill"
                                    min="0"
                                    step="1"
                                    value="0"
                                    placeholder="0"
                                    oninput="limparErroCampo(this); atualizarTotalAuxiliaresStep2()"
                                >
                            </div>

                            <div class="prog-field">
                                <label for="prog-aux-6h-tarde">Aux/Téc. Enfermagem — 6h Tarde</label>
                                <input
                                    type="number"
                                    id="prog-aux-6h-tarde"
                                    class="prog-input-pill"
                                    min="0"
                                    step="1"
                                    value="0"
                                    placeholder="0"
                                    oninput="limparErroCampo(this); atualizarTotalAuxiliaresStep2()"
                                >
                            </div>
                        </div>
                    </div>

                    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:16px 18px;">
                        <div style="font-size:0.88rem; font-weight:800; color:#0f172a; margin-bottom:12px;">
                            Leitos da unidade
                        </div>

                        <div class="prog-grid-2-step2">
                            <div class="prog-field">
                                <label for="prog-leitos-fisicos">Leitos disponíveis *</label>
                                <input
                                    type="number"
                                    id="prog-leitos-fisicos"
                                    class="prog-input-pill"
                                    min="1"
                                    step="1"
                                    placeholder="Ex: 40"
                                    oninput="limparErroCampo(this); recalcularIndicadoresProgramacao()"
                                >
                            </div>

                            <div class="prog-field">
                                <label for="prog-leitos-bloqueados">Leitos bloqueados</label>
                                <input
                                    type="number"
                                    id="prog-leitos-bloqueados"
                                    class="prog-input-pill"
                                    min="0"
                                    step="1"
                                    value="0"
                                    placeholder="0"
                                    oninput="limparErroCampo(this); recalcularIndicadoresProgramacao()"
                                >
                            </div>
                        </div>
                    </div>

                    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:16px 18px;">
                        <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;">
                            <div>
                                <div style="display:flex; align-items:center; gap:8px; font-size:0.88rem; font-weight:800; color:#0f172a;">
                                    <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                                        <path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                                        <circle cx="8.5" cy="7" r="4"></circle>
                                        <line x1="20" y1="8" x2="20" y2="14"></line>
                                        <line x1="23" y1="11" x2="17" y2="11"></line>
                                    </svg>
                                    <span>Equipe tem colaboradores novos? *</span>
                                </div>
                                <span style="font-size:0.75rem; color:#64748b; display:block; margin-top:2px;">
                                    Profissionais em integração que assumem quantidade reduzida de pacientes
                                </span>
                            </div>

                            <div style="display:inline-flex; gap:8px;">
                                <label class="prog-rem-choice-card choice-neutral" style="margin:0;">
                                    <input type="radio" name="prog_tem_novos" value="0" checked onchange="aoMudarTemColabNovos()">
                                    <div class="prog-rem-choice-body" style="padding: 7px 16px; border-radius:999px;">
                                        <strong>Não</strong>
                                    </div>
                                </label>
                                <label class="prog-rem-choice-card choice-in" style="margin:0;">
                                    <input type="radio" name="prog_tem_novos" value="1" onchange="aoMudarTemColabNovos()">
                                    <div class="prog-rem-choice-body" style="padding: 7px 16px; border-radius:999px;">
                                        <strong>Sim</strong>
                                    </div>
                                </label>
                            </div>
                        </div>

                        <div id="box-colaboradores-novos" style="display:none; margin-top:14px; padding-top:14px; border-top:1px dashed #cbd5e1;">
                            <div class="prog-grid-2-step2" style="align-items:center; margin-bottom:12px;">
                                <div class="prog-field">
                                    <label for="prog-qtd-colab-novos">Quantos colaboradores novos estão no turno? *</label>
                                    <input
                                        type="number"
                                        id="prog-qtd-colab-novos"
                                        class="prog-input-pill"
                                        min="1"
                                        max="20"
                                        step="1"
                                        value="1"
                                        oninput="limparErroCampo(this); renderizarCamposColabNovos()"
                                    >
                                </div>

                                <div style="background:#ecfdf5; border:1px solid #a7f3d0; border-radius:12px; padding:10px 14px; display:flex; align-items:center; justify-content:space-between;">
                                    <span style="font-size:0.78rem; font-weight:700; color:#065f46;">Total de pacientes com os novos</span>
                                    <strong id="lbl-total-pac-novos" style="font-size:1.05rem; font-weight:800; color:#059669;">0 pacientes</strong>
                                </div>
                            </div>

                            <div id="grid-inputs-colab-novos" style="display:grid; grid-template-columns:repeat(auto-fill, minmax(220px, 1fr)); gap:10px;"></div>
                        </div>
                    </div>
                </div>

                <div class="prog-footer-actions prog-footer-between">
                    <button type="button" class="btn btn-secondary" onclick="irParaStepProgramacao(1)">
                        ← Voltar
                    </button>
                    <button type="button" class="btn btn-primary" onclick="avancarStepProgramacao(2)">
                        Próximo →
                    </button>
                </div>
            </div>

            <div id="prog-step-3" class="prog-step-pane" style="display:none;">
                <div class="prog-section">
                    <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:14px;">
                        <div class="prog-section-title" id="lbl-step3-subtitulo" style="margin-bottom:0;">
                            Etapa 3.1 • Necessidade de Readequação da Equipe
                        </div>
                        <span id="badge-step3-subetapa" style="font-size:0.74rem; font-weight:800; color:#1e40af; background:#eff6ff; border:1px solid #bfdbfe; padding:4px 12px; border-radius:999px;">
                            Passo 1 de 2 • Readequação
                        </span>
                    </div>

                    <div id="prog-substep-3-1">
                        <div id="banner-mov-integrada-previa" style="display:none; margin-bottom:14px; padding:12px 15px; border-radius:12px; background:#eff6ff; border:1.5px solid #93c5fd; color:#1e3a8a; font-size:0.82rem; line-height:1.45;">
                            <strong>⇄ Movimentação Integrada detectada para este turno:</strong>
                            <div id="lista-mov-integrada-previa" style="margin-top:6px; display:flex; flex-direction:column; gap:5px;"></div>
                        </div>

                        <div id="prog-substep-3-1-pergunta">
                            <div class="prog-grid-2-step2" style="margin-bottom: 14px;">
                                <label class="prog-rem-choice-card choice-neutral">
                                    <input type="radio" name="prog_houve_remanejamento" value="NAO" checked onchange="aoMudarHouveRemanejamento()">
                                    <div class="prog-rem-choice-body">
                                        <span class="prog-rem-choice-icon icon-neutral">
                                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                                <polyline points="20 6 9 17 4 12"></polyline>
                                            </svg>
                                        </span>
                                        <div>
                                            <strong>Sem Nova Readequação</strong>
                                            <span>Avançar para Solicitação de Hora Extra</span>
                                        </div>
                                    </div>
                                </label>

                                <label class="prog-rem-choice-card choice-in">
                                    <input type="radio" name="prog_houve_remanejamento" value="SIM" onchange="aoMudarHouveRemanejamento()">
                                    <div class="prog-rem-choice-body">
                                        <span class="prog-rem-choice-icon icon-in">
                                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
                                                <polyline points="17 1 21 5 17 9"></polyline>
                                                <path d="M3 11V9a4 4 0 0 1 4-4h14"></path>
                                                <polyline points="7 23 3 19 7 15"></polyline>
                                                <path d="M21 13v2a4 4 0 0 1-4 4H3"></path>
                                            </svg>
                                        </span>
                                        <div>
                                            <strong>Houve readequação</strong>
                                            <span>Emprestar ou receber colaboradores (debita/credita nos dois setores)</span>
                                        </div>
                                    </div>
                                </label>
                            </div>
                        </div>

                        <div id="box-config-remanejamento" style="display:none; background:#f8fafc; border:1px solid #cbd5e1; border-radius:16px; padding:16px 18px;">
                            <div id="box-selecao-tipo-mov">
                                <div style="font-size:0.84rem; font-weight:800; color:#0f172a; margin-bottom:10px;">
                                    Qual foi o tipo de readequação? *
                                </div>

                                <div id="grid-tipo-mov-rem" class="prog-grid-2-step2">
                                    <label id="card-escolha-emprestar" class="prog-rem-choice-card choice-out">
                                        <input type="radio" name="prog_tipo_rem_mov" value="EMPRESTIMO" onchange="aoMudarTipoMovRemanejamento()">
                                        <div class="prog-rem-choice-body" style="padding:11px 14px;">
                                            <span class="prog-rem-choice-icon icon-out">
                                                <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3">
                                                    <line x1="7" y1="17" x2="17" y2="7"></line>
                                                    <polyline points="7 7 17 7 17 17"></polyline>
                                                </svg>
                                            </span>
                                            <div>
                                                <strong>Emprestar</strong>
                                                <span>Subtrai de mim e credita no setor de destino</span>
                                            </div>
                                        </div>
                                    </label>

                                    <label id="card-escolha-receber" class="prog-rem-choice-card choice-in">
                                        <input type="radio" name="prog_tipo_rem_mov" value="RECEBIMENTO" onchange="aoMudarTipoMovRemanejamento()">
                                        <div class="prog-rem-choice-body" style="padding:11px 14px;">
                                            <span class="prog-rem-choice-icon icon-in">
                                                <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3">
                                                    <line x1="17" y1="7" x2="7" y2="17"></line>
                                                    <polyline points="17 17 7 17 7 7"></polyline>
                                                </svg>
                                            </span>
                                            <div>
                                                <strong>Receber</strong>
                                                <span>Adiciona para mim e subtrai do setor de origem</span>
                                            </div>
                                        </div>
                                    </label>
                                </div>
                            </div>

                            <div id="box-qtd-cards-remanejamento" style="display:none;">
                                <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; padding-bottom:12px; margin-bottom:12px; border-bottom:1px dashed #cbd5e1;">
                                    <span id="badge-tipo-rem-ativo" class="status-pill pill-pendente" style="font-size:0.76rem;">
                                        Empréstimo de Colaboradores
                                    </span>
                                    <button
                                        type="button"
                                        class="btn btn-outline btn-sm"
                                        onclick="voltarEscolhaTipoRemanejamento()"
                                    >
                                        ← Alterar tipo (Emprestar / Receber)
                                    </button>
                                </div>

                                <div class="prog-grid-2-step2" style="align-items:center; margin-bottom: 12px;">
                                    <div class="prog-field">
                                        <label id="lbl-qtd-colab-rem" for="prog-qtd-colab-rem">Quantidade de colaboradores *</label>
                                        <input
                                            type="number"
                                            id="prog-qtd-colab-rem"
                                            class="prog-input-pill"
                                            min="1"
                                            max="15"
                                            step="1"
                                            value="1"
                                            oninput="limparErroCampo(this); renderizarCardsColaboradoresRem()"
                                        >
                                    </div>

                                    <div style="background:#eff6ff; border:1px solid #bfdbfe; border-radius:12px; padding:10px 14px; font-size:0.79rem; font-weight:700; color:#1e40af;">
                                        Preencha cada card e clique no botão para confirmar.
                                    </div>
                                </div>

                                <div id="container-cards-colaboradores-rem" style="display:flex; flex-direction:column; gap:10px;"></div>
                            </div>

                            <div id="prog-lista-remanejamentos-wrap" style="margin-top: 14px; display:none;">
                                <div class="prog-lista-header">Movimentações vinculadas ao turno</div>
                                <div id="prog-lista-remanejamentos" class="prog-rem-items"></div>
                            </div>
                        </div>

                        <div class="prog-footer-actions prog-footer-between" style="margin-top: 18px;">
                            <button type="button" class="btn btn-secondary" onclick="irParaStepProgramacao(2)">
                                ← Voltar
                            </button>
                            <button type="button" class="btn btn-primary" onclick="avancarSubstep3ParaHoraExtra()">
                                Próximo: Solicitar Hora Extra →
                            </button>
                        </div>
                    </div>

                    <div id="prog-substep-3-2" style="display:none;">
                        <div class="prog-grid-2-step2" style="margin-bottom: 14px;">
                            <label class="prog-rem-choice-card choice-neutral">
                                <input type="radio" name="prog_houve_he" value="NAO" checked onchange="aoMudarHouveHoraExtra()">
                                <div class="prog-rem-choice-body">
                                    <span class="prog-rem-choice-icon icon-neutral">
                                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3">
                                            <polyline points="20 6 9 17 4 12"></polyline>
                                        </svg>
                                    </span>
                                    <div>
                                        <strong>Não solicitar hora extra</strong>
                                        <span>Avançar direto para o Resumo</span>
                                    </div>
                                </div>
                            </label>

                            <label class="prog-rem-choice-card choice-he">
                                <input type="radio" name="prog_houve_he" value="SIM" onchange="aoMudarHouveHoraExtra()">
                                <div class="prog-rem-choice-body">
                                    <span class="prog-rem-choice-icon icon-he">
                                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3">
                                            <circle cx="12" cy="12" r="10"></circle>
                                            <polyline points="12 6 12 12 16 14"></polyline>
                                        </svg>
                                    </span>
                                    <div>
                                        <strong>Solicitar Hora Extra</strong>
                                        <span>Enviar pedido de cobertura para aprovação</span>
                                    </div>
                                </div>
                            </label>
                        </div>

                        <div id="prog-box-hora-extra" class="prog-remanejamento-box mode-he" style="display:none;">
                            <div class="prog-rem-box-header">
                                <span class="prog-mode-badge badge-he">
                                    🕒 SOLICITAÇÃO DE HORA EXTRA
                                </span>
                                <span class="prog-rem-hint">Informe a quantidade, o gestor aprovador e as justificativas</span>
                            </div>

                            <div class="prog-grid-2-step2" style="margin-bottom: 12px;">
                                <div class="prog-field">
                                    <label for="prog-he-select-autorizador">Para qual gestor solicitar a Hora Extra? *</label>
                                    <select id="prog-he-select-autorizador" class="prog-input-pill prog-control-h" onchange="limparErroCampo(this)">
                                        <option value="">Selecione o gestor aprovador...</option>
                                    </select>
                                </div>

                                <div class="prog-field">
                                    <label for="prog-qtd-horas-extras">Quantidade de Horas Extras (funcionários) *</label>
                                    <input
                                        type="number"
                                        id="prog-qtd-horas-extras"
                                        class="prog-input-pill prog-control-h"
                                        min="1"
                                        max="15"
                                        step="1"
                                        value="1"
                                        placeholder="Ex: 3"
                                        oninput="limparErroCampo(this); renderizarCardsHorasExtras()"
                                    >
                                </div>
                            </div>

                            <div id="container-cards-horas-extras" style="display:flex; flex-direction:column; gap:10px;"></div>
                        </div>

                        <div class="prog-footer-actions prog-footer-between" style="margin-top: 18px;">
                            <button type="button" class="btn btn-secondary" onclick="voltarParaSubstep3Remanejamento()">
                                ← Voltar para Readequação
                            </button>
                            <button type="button" class="btn btn-primary" onclick="avancarStepProgramacao(3)">
                                Ver Resumo →
                            </button>
                        </div>
                    </div>
                </div>
            </div>

            <div id="prog-step-4" class="prog-step-pane" style="display:none;">
                <div class="prog-section" style="display:flex; flex-direction:column; gap:18px;">
                    <div class="prog-section-title" style="margin-bottom:0;">Resumo consolidado do turno</div>

                    <div style="background:#f0fdf4; border:1px solid #bbf7d0; border-radius:16px; padding:16px 18px;">
                        <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:#047857; margin-bottom:10px;">
                            1. Identificação do Turno
                        </div>
                        <div class="prog-resumo-contexto" style="background:transparent; border:none; padding:0;">
                            <div>
                                <span class="prog-resumo-lbl">Unidade Assistencial</span>
                                <strong id="resumo-unidade-nome">--</strong>
                            </div>
                            <div>
                                <span class="prog-resumo-lbl">Data e Turno</span>
                                <strong id="resumo-data-turno">--</strong>
                            </div>
                            <div>
                                <span class="prog-resumo-lbl">Enfermeiro(a) Responsável</span>
                                <strong id="resumo-enfermeiros-nomes">--</strong>
                            </div>
                        </div>
                    </div>

                    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:16px; padding:16px 18px;">
                        <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:#334155; margin-bottom:12px;">
                            2. Dimensionamento da Equipe
                        </div>

                        <div style="background:#ffffff; border:1.5px solid #cbd5e1; border-radius:14px; padding:14px 16px; margin-bottom:12px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:12px;">
                            <div>
                                <span style="display:block; font-size:0.76rem; font-weight:700; color:#64748b;">Total de Aux/Téc. Programados na Escala</span>
                                <div style="display:flex; align-items:baseline; gap:8px; margin-top:2px;">
                                    <strong id="stat-prog-base" style="font-size:1.75rem; font-weight:800; color:#0f172a;">0</strong>
                                    <span style="font-size:0.82rem; font-weight:600; color:#475569;">colaboradores escalados</span>
                                </div>
                            </div>

                            <div style="display:flex; flex-wrap:wrap; gap:8px;">
                                <div style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:10px; padding:7px 12px; text-align:center; min-width:102px;">
                                    <span style="display:block; font-size:0.68rem; font-weight:700; color:#64748b; text-transform:uppercase;">Plantão 12h</span>
                                    <strong id="stat-prog-12h-val" style="font-size:0.95rem; font-weight:800; color:#0f172a;">0 colab.</strong>
                                </div>
                                <div style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:10px; padding:7px 12px; text-align:center; min-width:102px;">
                                    <span style="display:block; font-size:0.68rem; font-weight:700; color:#64748b; text-transform:uppercase;">6h Manhã</span>
                                    <strong id="stat-prog-6hm-val" style="font-size:0.95rem; font-weight:800; color:#0f172a;">0 colab.</strong>
                                </div>
                                <div style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:10px; padding:7px 12px; text-align:center; min-width:102px;">
                                    <span style="display:block; font-size:0.68rem; font-weight:700; color:#64748b; text-transform:uppercase;">6h Tarde</span>
                                    <strong id="stat-prog-6ht-val" style="font-size:0.95rem; font-weight:800; color:#0f172a;">0 colab.</strong>
                                </div>
                            </div>
                        </div>

                        <div class="prog-equipe-cards" style="margin-top:0;">
                            <div class="prog-mini-stat" style="background:#ffffff;">
                                <span class="prog-mini-lbl">Empréstimo</span>
                                <strong class="prog-mini-val val-red" id="stat-prog-emp">-0</strong>
                            </div>
                            <div class="prog-mini-stat" style="background:#ffffff;">
                                <span class="prog-mini-lbl">Recebidos</span>
                                <strong class="prog-mini-val val-green" id="stat-prog-rec">+0</strong>
                            </div>
                            <div class="prog-mini-stat stat-highlight">
                                <span class="prog-mini-lbl">Quadro Colaboradores</span>
                                <strong class="prog-mini-val val-blue" id="stat-prog-efetivos">0</strong>
                            </div>
                            <div class="prog-mini-stat" style="background:#eff6ff; border-color:#bfdbfe;">
                                <span class="prog-mini-lbl" style="color:#1e40af;">Solicitação HE</span>
                                <strong class="prog-mini-val" style="color:#1d4ed8;" id="stat-prog-he">0</strong>
                            </div>
                        </div>

                        <div id="resumo-box-novos" style="display:none; margin-top: 12px; padding: 12px 14px; border-radius: 12px; background: #ffffff; border: 1px solid #a7f3d0;">
                            <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; color:#047857; margin-bottom:8px;" id="resumo-novos-titulo">
                                Colaboradores Novos
                            </div>
                            <div id="resumo-novos-cards" style="display:flex; flex-wrap:wrap; gap:8px;"></div>
                        </div>
                    </div>

                    <div id="resumo-box-cobertura-extra" style="display:none; background:#eff6ff; border:1px solid #bfdbfe; border-radius:16px; padding:16px 18px;">
                        <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:#1e40af; margin-bottom:8px;">
                            3. Movimentações e Solicitações de Hora Extra
                        </div>
                        <div id="resumo-cobertura-extra-texto" style="font-size:0.84rem; color:#1e3a8a; line-height:1.55;">--</div>
                    </div>

                    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:16px; padding:16px 18px;">
                        <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:#334155; margin-bottom:12px;">
                            4. Ocupação de Leitos e Indicadores Assistenciais
                        </div>

                        <div class="prog-kpi-grid">
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Leitos disponíveis</span>
                                <strong class="prog-kpi-val" id="ind-leitos-fisicos">0</strong>
                            </div>
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Internados (Censo MV)</span>
                                <strong class="prog-kpi-val" id="ind-pacientes-internados">0</strong>
                            </div>
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Leitos vagos</span>
                                <strong class="prog-kpi-val" id="ind-leitos-vagos">0</strong>
                            </div>
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Taxa de ocupação</span>
                                <strong class="prog-kpi-val" id="ind-taxa-ocupacao">0,00%</strong>
                            </div>
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Pacientes / colab.</span>
                                <strong class="prog-kpi-val" id="ind-pac-por-colab">0,00</strong>
                            </div>
                            <div class="prog-kpi-box" style="background:#ffffff;">
                                <span class="prog-kpi-lbl">Leitos / colab.</span>
                                <strong class="prog-kpi-val" id="ind-leitos-por-colab">0,00</strong>
                            </div>
                        </div>

                        <div class="prog-ocupacao-bar-wrap">
                            <div class="prog-ocupacao-top">
                                <span>Ocupação hospitalar</span>
                                <span id="lbl-ocupacao-detalhe">0 pacientes em 0 leitos operacionais</span>
                            </div>
                            <div class="prog-ocupacao-track">
                                <div id="barra-ocupacao-fill" class="prog-ocupacao-fill" style="width: 0%;"></div>
                            </div>
                        </div>
                    </div>

                    <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:16px; padding:16px 18px;">
                        <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:#334155; margin-bottom:8px;">
                            5. Observações Gerais do Turno
                        </div>
                        <textarea
                            id="prog-observacao"
                            class="textarea-control"
                            style="min-height: 72px;"
                            placeholder="Digite aqui observações adicionais do turno (opcional)..."
                            oninput="atualizarPreviewObservacaoResumo()"
                        ></textarea>
                        <div id="preview-obs-resumo-box" style="margin-top:8px; padding:8px 12px; border-radius:10px; background:#f8fafc; border:1px dashed #cbd5e1; font-size:0.8rem; color:#475569;">
                            <strong>Pré-visualização no relatório:</strong> <span id="lbl-preview-obs-resumo">Nenhuma observação adicional digitada.</span>
                        </div>
                    </div>
                </div>

                <div class="prog-footer-actions prog-footer-between">
                    <button type="button" class="btn btn-secondary" onclick="irParaStepProgramacao(3)">
                        ← Voltar
                    </button>
                    <button type="button" id="btn-salvar-programacao" class="btn btn-primary" onclick="salvarProgramacaoAssistencial()">
                        Salvar Relatório
                    </button>
                </div>
            </div>

        </div>

        <div id="view-prog-consultar" class="prog-card-main" style="display:none;">
            <div class="prog-header">
                <div class="prog-header-left">
                    <div class="prog-header-icon">
                        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <rect x="3" y="4" width="18" height="18" rx="2"></rect>
                            <line x1="16" y1="2" x2="16" y2="6"></line>
                            <line x1="8" y1="2" x2="8" y2="6"></line>
                            <line x1="3" y1="10" x2="21" y2="10"></line>
                        </svg>
                    </div>
                    <div>
                        <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
                            <h2 class="prog-title">Consultar Relatórios</h2>
                            <span class="prog-sync-pill">
                                <span class="prog-sync-dot"></span>
                                <span>Tempo real ativo</span>
                            </span>
                        </div>
                        <p class="prog-subtitle">Selecione uma pasta pela data e clique no cartão do setor para visualizar o relatório completo</p>
                    </div>
                </div>

                <div class="prog-header-actions">
                    <select id="filtro-bento-turno" class="prog-input-pill" style="width: 145px; padding: 8px 12px; font-size: 0.82rem;" onchange="filtrarBentoRelatoriosProg()">
                        <option value="TODOS">Todos turnos</option>
                        <option value="DIURNO">Diurno</option>
                        <option value="NOTURNO">Noturno</option>
                    </select>
                    <input
                        type="text"
                        id="filtro-bento-relatorios"
                        class="prog-input-pill"
                        style="width: 210px; padding: 8px 14px; font-size: 0.82rem;"
                        placeholder="Filtrar data ou unidade..."
                        oninput="filtrarBentoRelatoriosProg()"
                    >
                    <button type="button" class="btn btn-primary" onclick="alternarVisaoProgramacao('GERAR')">
                        + Novo Relatório
                    </button>
                </div>
            </div>

            <div id="grid-bento-relatorios-prog">
                <div style="text-align:center; color:#64748b; padding:28px;">
                    Carregando relatórios...
                </div>
            </div>
        </div>

    </div>
</section>

<div id="modal-detalhe-relatorio-prog" class="modal-backdrop">
    <div class="modal-card modal-lg">
        <div class="modal-header">
            <div>
                <h3 id="det-rel-titulo">Relatório Assistencial</h3>
                <div class="modal-info" id="det-rel-subtitulo">--</div>
            </div>
            <div style="display:flex; gap:8px;">
                <button type="button" class="btn btn-outline btn-sm" id="btn-det-rel-editar">Editar no Formulário</button>
                <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalDetalheRelatorioProg()">Fechar</button>
            </div>
        </div>

        <div class="modal-body-scroll" id="det-rel-conteudo"></div>
    </div>
</div>

<script>
    const OPCOES_JUSTIFICATIVA_RECEBIMENTO_HE = [
        "Selecionar justificativa",
        "Ausência de colaborador",
        "Licença médica de até 15 dias",
        "Licença médica superior a 15 dias",
        "Vaga não substituída",
        "Aumento da demanda do setor",
        "Outro"
    ];

    const OPCOES_JUSTIFICATIVA_EMPRESTIMO = [
        "Selecionar justificativa",
        "Sobra de colaborador",
        "Redução de ocupação",
        "Outro"
    ];

    const SVG_USER_PLUS = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="8.5" cy="7" r="4"></circle><line x1="20" y1="8" x2="20" y2="14"></line><line x1="23" y1="11" x2="17" y2="11"></line></svg>`;
    const SVG_CHECK_CIRCLE = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>`;

    let progAprovadoresHoraExtra = [];
    let progStepAtual = 1;
    let progSubstep3Atual = 1;
    let progTurnoAtual = "";
    let progTodasUnidadesCenso = [];
    let progPacientesInternadosAtual = 0;
    let progRemanejamentosLista = [];
    let progEnfermeirosSelecionados = [];
    let progRelatoriosAnterioresCache = [];
    let pastasAbertasProg = new Set();
    let primeiraCargaPastasProg = true;
    let timerBuscaEnfermeiroProg = null;
    let _abortControllerProgCtx = null;
    let _timerRealtimeBentoProg = null;
    let _ultimoHashBentoProg = "";

    const PROG_STEPS_META = {
        1: { titulo: "Etapa 1 de 4 • Unidade e Turno", pct: 25 },
        2: { titulo: "Etapa 2 de 4 • Equipe e Leitos", pct: 50 },
        3: { titulo: "Etapa 3 de 4 • Readequação e Solicitação HE", pct: 75 },
        4: { titulo: "Etapa 4 de 4 • Resumo", pct: 100 },
    };

    function _escaparHtmlProg(texto) {
        return String(texto ?? "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    function _setTextSafe(id, texto) {
        const el = document.getElementById(id);
        if (el) el.innerText = texto;
    }

    function marcarErroCampo(elOrId) {
        const el = typeof elOrId === "string" ? document.getElementById(elOrId) : elOrId;
        if (!el) return;
        el.classList.remove("prog-field-error");
        void el.offsetWidth;
        el.classList.add("prog-field-error");
        if (typeof el.focus === "function") el.focus();
    }

    function limparErroCampo(elOrId) {
        const el = typeof elOrId === "string" ? document.getElementById(elOrId) : elOrId;
        if (el) el.classList.remove("prog-field-error");
    }

    function limparTodosErrosCampos() {
        document.querySelectorAll(".prog-field-error").forEach(el => el.classList.remove("prog-field-error"));
    }

    function formatarDecimalBR(valor) {
        return Number(valor || 0).toLocaleString("pt-BR", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    }

    function obterTotalAuxiliaresStep2() {
        const v12 = Math.max(0, parseInt(document.getElementById("prog-aux-12h")?.value || "0", 10));
        const v6m = Math.max(0, parseInt(document.getElementById("prog-aux-6h-manha")?.value || "0", 10));
        const v6t = Math.max(0, parseInt(document.getElementById("prog-aux-6h-tarde")?.value || "0", 10));
        return v12 + v6m + v6t;
    }

    function atualizarTotalAuxiliaresStep2() {
        const total = obterTotalAuxiliaresStep2();
        _setTextSafe("lbl-total-aux-step2", total);
        recalcularIndicadoresProgramacao();
    }

    function _parsearBlocosObservacaoSalva(obsRaw) {
        const partes = (obsRaw || "").split("|").map(s => s.trim()).filter(Boolean);
        const res = {
            enfermeiro: "",
            enfermeirosLista: [],
            horaExtra: "",
            movimentacoes: "",
            obsLivre: [],
        };

        for (const p of partes) {
            if (p.startsWith("Enfermeiro(a):")) {
                const enfStr = p.replace("Enfermeiro(a):", "").trim();
                res.enfermeiro = enfStr;
                enfStr.split(",").forEach((item, idx) => {
                    const pedacos = item.trim().split(" - ");
                    if (pedacos.length >= 2) {
                        res.enfermeirosLista.push({
                            id: -(idx + 1),
                            cracha: pedacos[0].trim(),
                            nome: pedacos.slice(1).join(" - ").trim(),
                            centro_custo: "",
                        });
                    }
                });
            } else if (p.startsWith("Hora Extra") || p.startsWith("Solicitação Hora Extra")) {
                res.horaExtra = p;
            } else if (p.startsWith("Movimentações:")) {
                res.movimentacoes = p.replace("Movimentações:", "").trim();
            } else if (p.startsWith("Obs:")) {
                const limpo = p.replace(/^Obs:\s*/i, "").trim();
                if (limpo && !limpo.startsWith("Enfermeiro(a):")) {
                    res.obsLivre.push(limpo);
                }
            } else if (!p.startsWith("Composição:") && !p.startsWith("Novos (") && !p.startsWith("[Rascunho automático")) {
                res.obsLivre.push(p);
            }
        }
        return res;
    }

    function atualizarPreviewObservacaoResumo() {
        const txt = (document.getElementById("prog-observacao")?.value || "").trim();
        _setTextSafe("lbl-preview-obs-resumo", txt || "Nenhuma observação adicional digitada.");
    }

    function aoMudarTemColabNovos() {
        const val = document.querySelector('input[name="prog_tem_novos"]:checked')?.value || "0";
        const box = document.getElementById("box-colaboradores-novos");
        if (!box) return;
        if (val === "1") {
            box.style.display = "block";
            renderizarCamposColabNovos();
        } else {
            box.style.display = "none";
            const grid = document.getElementById("grid-inputs-colab-novos");
            if (grid) grid.innerHTML = "";
            _setTextSafe("lbl-total-pac-novos", "0 pacientes");
        }
    }

    function renderizarCamposColabNovos(valoresAnteriores = null) {
        const qtd = Math.min(20, Math.max(1, parseInt(document.getElementById("prog-qtd-colab-novos")?.value || "1", 10)));
        const grid = document.getElementById("grid-inputs-colab-novos");
        if (!grid) return;

        const valoresAtuais = valoresAnteriores || Array.from(grid.querySelectorAll("input[data-colab-novo-idx]")).map(inp => inp.value);

        grid.innerHTML = Array.from({ length: qtd }, (_, i) => {
            const num = String(i + 1).padStart(2, "0");
            const valPrevio = valoresAtuais[i] !== undefined ? valoresAtuais[i] : "";
            return `
                <div style="background:#ffffff; border:1.5px solid #cbd5e1; border-radius:14px; padding:12px 14px;">
                    <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:8px;">
                        <span style="font-size:0.82rem; font-weight:800; color:#0f172a;">Colaborador Novo ${num}</span>
                        <span style="font-size:0.68rem; font-weight:700; color:#059669; background:#ecfdf5; padding:2px 8px; border-radius:999px;">Em integração</span>
                    </div>
                    <label for="inp-colab-novo-${i}" style="display:block; font-size:0.75rem; font-weight:600; color:#475569; margin-bottom:5px;">
                        Pacientes sob responsabilidade *
                    </label>
                    <input
                        type="number"
                        id="inp-colab-novo-${i}"
                        data-colab-novo-idx="${i}"
                        class="prog-input-pill"
                        style="padding: 8px 12px; font-size:0.88rem;"
                        min="1"
                        step="1"
                        value="${_escaparHtmlProg(valPrevio)}"
                        placeholder="Ex: 2"
                        oninput="limparErroCampo(this); atualizarSomaPacientesColabNovos()"
                    >
                </div>
            `;
        }).join("");

        atualizarSomaPacientesColabNovos();
    }

    function atualizarSomaPacientesColabNovos() {
        const inputs = document.querySelectorAll("#grid-inputs-colab-novos input[data-colab-novo-idx]");
        let total = 0;
        inputs.forEach(inp => {
            total += Math.max(0, parseInt(inp.value || "0", 10));
        });
        _setTextSafe("lbl-total-pac-novos", `${total} ${total === 1 ? "paciente" : "pacientes"}`);
        return total;
    }

    function obterDetalheColabNovos() {
        const temNovos = document.querySelector('input[name="prog_tem_novos"]:checked')?.value === "1";
        if (!temNovos) return { tem_novos: false, lista: [], total_pacientes: 0 };

        const inputs = Array.from(document.querySelectorAll("#grid-inputs-colab-novos input[data-colab-novo-idx]"));
        const lista = inputs.map((inp, idx) => ({
            colaborador: idx + 1,
            pacientes: Math.max(0, parseInt(inp.value || "0", 10)),
            input_id: inp.id,
        }));
        const totalPac = lista.reduce((acc, item) => acc + item.pacientes, 0);
        return { tem_novos: true, lista, total_pacientes: totalPac };
    }

    function renderizarBannerMovimentacoesIntegradas() {
        const banner = document.getElementById("banner-mov-integrada-previa");
        const listaEl = document.getElementById("lista-mov-integrada-previa");
        if (!banner || !listaEl) return;

        const integradas = progRemanejamentosLista.filter(r => r.origem_integrada);
        if (!integradas.length) {
            banner.style.display = "none";
            listaEl.innerHTML = "";
            return;
        }

        banner.style.display = "block";
        listaEl.innerHTML = integradas.map(r => {
            const isEmp = r.tipo === "EMPRESTIMO";
            const acaoTxt = isEmp
                ? `Saída (Empréstimo de -${r.quantidade} colab.) para`
                : `Entrada (Recebimento de +${r.quantidade} colab.) vinda de`;
            return `
                <div style="background:#ffffff; border:1px solid #bfdbfe; border-radius:8px; padding:6px 10px; font-size:0.79rem;">
                    • ${acaoTxt} <strong>${_escaparHtmlProg(r.unidade_contraparte)}</strong>
                    ${r.justificativa ? `<span style="color:#475569;">(${_escaparHtmlProg(r.justificativa)})</span>` : ""}
                </div>
            `;
        }).join("");
    }

    function irParaSubstep3(sub) {
        progSubstep3Atual = sub;
        const pane31 = document.getElementById("prog-substep-3-1");
        const pane32 = document.getElementById("prog-substep-3-2");
        if (pane31) pane31.style.display = sub === 1 ? "block" : "none";
        if (pane32) pane32.style.display = sub === 2 ? "block" : "none";

        if (sub === 1) {
            _setTextSafe("lbl-step3-subtitulo", "Etapa 3.1 • Necessidade de Readequação da Equipe");
            _setTextSafe("badge-step3-subetapa", "Passo 1 de 2 • Readequação");
            _setTextSafe("lbl-prog-step-pct", "75% concluído");
            const barraFill = document.getElementById("barra-prog-step-fill");
            if (barraFill) barraFill.style.width = "75%";
            renderizarBannerMovimentacoesIntegradas();
        } else {
            _setTextSafe("lbl-step3-subtitulo", "Etapa 3.2 • Solicitação de Hora Extra");
            _setTextSafe("badge-step3-subetapa", "Passo 2 de 2 • Solicitação HE");
            _setTextSafe("lbl-prog-step-pct", "88% concluído");
            const barraFill = document.getElementById("barra-prog-step-fill");
            if (barraFill) barraFill.style.width = "88%";
            garantirAprovadoresHoraExtraCarregados();
        }
    }

    function voltarEscolhaTipoRemanejamento() {
        progRemanejamentosLista = progRemanejamentosLista.filter(item => item.origem_integrada);
        renderizarListaRemanejamentos();
        recalcularIndicadoresProgramacao();

        document.querySelectorAll('input[name="prog_tipo_rem_mov"]').forEach(r => { r.checked = false; });

        const perg31 = document.getElementById("prog-substep-3-1-pergunta");
        const boxSelTipo = document.getElementById("box-selecao-tipo-mov");
        const boxQtd = document.getElementById("box-qtd-cards-remanejamento");

        if (perg31) perg31.style.display = "block";
        if (boxSelTipo) boxSelTipo.style.display = "block";
        if (boxQtd) boxQtd.style.display = "none";
    }

    function aoMudarHouveRemanejamento() {
        const val = document.querySelector('input[name="prog_houve_remanejamento"]:checked')?.value || "NAO";
        const boxConfig = document.getElementById("box-config-remanejamento");
        const boxSelTipo = document.getElementById("box-selecao-tipo-mov");
        const boxQtd = document.getElementById("box-qtd-cards-remanejamento");

        if (val === "SIM") {
            if (boxConfig) boxConfig.style.display = "block";
            if (boxSelTipo) boxSelTipo.style.display = "block";
            if (boxQtd) boxQtd.style.display = "none";
            renderizarListaRemanejamentos();
        } else {
            progRemanejamentosLista = progRemanejamentosLista.filter(item => item.origem_integrada);
            if (progRemanejamentosLista.length > 0) {
                if (boxConfig) boxConfig.style.display = "block";
                if (boxSelTipo) boxSelTipo.style.display = "none";
                if (boxQtd) boxQtd.style.display = "none";
            } else if (boxConfig) {
                boxConfig.style.display = "none";
            }
            renderizarListaRemanejamentos();
            recalcularIndicadoresProgramacao();
        }
    }

    function aoMudarTipoMovRemanejamento() {
        limparErroCampo("grid-tipo-mov-rem");
        const tipoMov = document.querySelector('input[name="prog_tipo_rem_mov"]:checked')?.value || "";
        if (!tipoMov) return;

        progRemanejamentosLista = progRemanejamentosLista.filter(item => item.origem_integrada);
        renderizarListaRemanejamentos();
        recalcularIndicadoresProgramacao();

        const perg31 = document.getElementById("prog-substep-3-1-pergunta");
        const boxSelTipo = document.getElementById("box-selecao-tipo-mov");
        const boxQtd = document.getElementById("box-qtd-cards-remanejamento");
        const badgeTipo = document.getElementById("badge-tipo-rem-ativo");

        if (perg31) perg31.style.display = "none";
        if (boxSelTipo) boxSelTipo.style.display = "none";
        if (boxQtd) boxQtd.style.display = "block";

        if (badgeTipo) {
            if (tipoMov === "EMPRESTIMO") {
                badgeTipo.className = "status-pill pill-expirado";
                badgeTipo.innerText = "↗ Empréstimo de Colaboradores (Débito aqui • Crédito no destino)";
            } else {
                badgeTipo.className = "status-pill pill-analisada";
                badgeTipo.innerText = "↙ Recebimento de Colaboradores (Crédito aqui • Débito na origem)";
            }
        }

        _setTextSafe(
            "lbl-qtd-colab-rem",
            tipoMov === "EMPRESTIMO"
                ? "Quantidade de colaboradores emprestados *"
                : "Quantidade de colaboradores recebidos *"
        );
        renderizarCardsColaboradoresRem();
    }

    function renderizarCardsColaboradoresRem() {
        const tipoMov = document.querySelector('input[name="prog_tipo_rem_mov"]:checked')?.value || "";
        const container = document.getElementById("container-cards-colaboradores-rem");
        if (!container || !tipoMov) return;

        const qtd = Math.min(15, Math.max(1, parseInt(document.getElementById("prog-qtd-colab-rem")?.value || "1", 10)));
        const isEmp = tipoMov === "EMPRESTIMO";
        const atualUnidade = document.getElementById("prog-select-unidade")?.value || "";
        const opcoesCC = progTodasUnidadesCenso
            .filter(u => u.nome_unidade !== atualUnidade)
            .map(u => `<option value="${_escaparHtmlProg(u.nome_unidade)}">${_escaparHtmlProg(u.nome_unidade)}</option>`)
            .join("");

        const opcoesJust = isEmp ? OPCOES_JUSTIFICATIVA_EMPRESTIMO : OPCOES_JUSTIFICATIVA_RECEBIMENTO_HE;
        const tituloCard = isEmp ? "Empréstimo" : "Recebimento";
        const labelCC = isEmp ? "Centro de Custo / Unidade de destino *" : "Centro de Custo / Unidade de origem *";
        const labelJust = isEmp ? "Justificativa de empréstimo *" : "Justificativa de recebimento *";
        const corBorda = isEmp ? "#fecaca" : "#a7f3d0";
        const btnStateClass = isEmp ? "btn-state-out" : "btn-state-in";
        const textoBtn = isEmp ? "Adicionar Colaborador Emprestado" : "Adicionar Colaborador Recebido";

        container.innerHTML = Array.from({ length: qtd }, (_, i) => {
            const num = String(i + 1).padStart(2, "0");
            const optionsJustHtml = opcoesJust
                .map((op, idx) => `<option value="${_escaparHtmlProg(op)}" ${idx === 0 ? "selected" : ""}>${_escaparHtmlProg(op)}</option>`)
                .join("");

            return `
                <div id="card-rem-colab-${i}" style="background:#ffffff; border:1.5px solid ${corBorda}; border-radius:14px; padding:14px 16px;">
                    <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:10px;">
                        <strong style="font-size:0.88rem; color:#0f172a;">Colaborador ${num} • ${tituloCard}</strong>
                        <span id="status-card-rem-${i}" style="font-size:0.72rem; font-weight:700; color:#64748b;">Pendente</span>
                    </div>

                    <div class="prog-grid-2-step2" style="margin-bottom: 10px;">
                        <div class="prog-field">
                            <label for="sel-cc-rem-colab-${i}">${labelCC}</label>
                            <select id="sel-cc-rem-colab-${i}" class="prog-input-pill prog-control-h" onchange="limparErroCampo(this)">
                                <option value="">Selecione a unidade...</option>
                                ${opcoesCC}
                            </select>
                        </div>

                        <div class="prog-field">
                            <label for="sel-just-rem-colab-${i}">${labelJust}</label>
                            <select id="sel-just-rem-colab-${i}" class="prog-input-pill prog-control-h" onchange="limparErroCampo(this); aoMudarSelectJustColabRem(${i})">
                                ${optionsJustHtml}
                            </select>
                        </div>
                    </div>

                    <div id="outro-wrap-rem-colab-${i}" style="display:none; margin-bottom: 10px;">
                        <textarea
                            id="outro-txt-rem-colab-${i}"
                            class="textarea-control"
                            style="min-height:66px;"
                            placeholder="Descreva o motivo (mínimo 10 caracteres)..."
                            oninput="limparErroCampo(this)"
                        ></textarea>
                    </div>

                    <button
                        type="button"
                        id="btn-add-card-rem-${i}"
                        class="prog-card-action-btn ${btnStateClass}"
                        onclick="confirmarCardColaboradorRem(${i})"
                    >
                        ${SVG_USER_PLUS}
                        <span>${textoBtn} ${num}</span>
                    </button>
                </div>
            `;
        }).join("");
    }

    function aoMudarSelectJustColabRem(idx) {
        const val = document.getElementById(`sel-just-rem-colab-${idx}`)?.value || "";
        const wrapOutro = document.getElementById(`outro-wrap-rem-colab-${idx}`);
        if (wrapOutro) {
            wrapOutro.style.display = val === "Outro" ? "block" : "none";
        }
    }

    function confirmarCardColaboradorRem(idx) {
        const num = String(idx + 1).padStart(2, "0");
        const tipoMov = document.querySelector('input[name="prog_tipo_rem_mov"]:checked')?.value || "";
        if (!tipoMov) {
            marcarErroCampo("grid-tipo-mov-rem");
            mostrarToast("Selecione o tipo de readequação (Emprestar ou Receber).", true);
            return;
        }

        const selCC = document.getElementById(`sel-cc-rem-colab-${idx}`);
        const ccUnidade = (selCC?.value || "").trim();
        if (!ccUnidade) {
            marcarErroCampo(selCC);
            mostrarToast(`Colaborador ${num}: selecione o Centro de Custo / Unidade.`, true);
            return;
        }

        const selJust = document.getElementById(`sel-just-rem-colab-${idx}`);
        const justSel = selJust?.value || "Selecionar justificativa";
        if (!justSel || justSel === "Selecionar justificativa") {
            marcarErroCampo(selJust);
            mostrarToast(`Colaborador ${num}: escolha uma justificativa válida antes de adicionar.`, true);
            return;
        }

        let justFinal = justSel;
        if (justSel === "Outro") {
            const txtEl = document.getElementById(`outro-txt-rem-colab-${idx}`);
            const txtOutro = (txtEl?.value || "").trim();
            if (txtOutro.length <= 10) {
                marcarErroCampo(txtEl);
                mostrarToast(`Colaborador ${num}: descreva a justificativa 'Outro' com mais de 10 caracteres.`, true);
                return;
            }
            justFinal = `Outro: ${txtOutro}`;
        }

        progRemanejamentosLista = progRemanejamentosLista.filter(item => item.card_idx !== idx || item.origem_integrada);
        progRemanejamentosLista.push({
            card_idx: idx,
            colaborador_num: num,
            tipo: tipoMov,
            quantidade: 1,
            unidade_contraparte: ccUnidade,
            justificativa: justFinal,
            origem_integrada: false,
        });

        const badgeSt = document.getElementById(`status-card-rem-${idx}`);
        if (badgeSt) {
            badgeSt.innerText = "✓ Confirmado";
            badgeSt.style.color = "#1d4ed8";
        }
        const btnCard = document.getElementById(`btn-add-card-rem-${idx}`);
        if (btnCard) {
            btnCard.classList.add("btn-state-confirmed");
            btnCard.innerHTML = `${SVG_CHECK_CIRCLE}<span>Colaborador ${num} Adicionado</span>`;
        }

        renderizarListaRemanejamentos();
        recalcularIndicadoresProgramacao();
        mostrarToast(`Colaborador ${num} adicionado com sucesso!`);
    }

    function avancarSubstep3ParaHoraExtra() {
        const houveRem = document.querySelector('input[name="prog_houve_remanejamento"]:checked')?.value || "NAO";
        if (houveRem === "NAO") {
            progRemanejamentosLista = progRemanejamentosLista.filter(item => item.origem_integrada);
            renderizarListaRemanejamentos();
            recalcularIndicadoresProgramacao();
            irParaSubstep3(2);
            return;
        }

        const tipoMov = document.querySelector('input[name="prog_tipo_rem_mov"]:checked')?.value || "";
        if (!tipoMov) {
            marcarErroCampo("grid-tipo-mov-rem");
            mostrarToast("Selecione se a readequação foi Emprestar ou Receber.", true);
            return;
        }

        const qtdEsperada = Math.min(15, Math.max(1, parseInt(document.getElementById("prog-qtd-colab-rem")?.value || "1", 10)));
        const propriosConfirmados = progRemanejamentosLista.filter(x => !x.origem_integrada);
        if (propriosConfirmados.length < qtdEsperada) {
            for (let i = 0; i < qtdEsperada; i++) {
                if (!propriosConfirmados.some(x => x.card_idx === i)) {
                    marcarErroCampo(`card-rem-colab-${i}`);
                    break;
                }
            }
            mostrarToast(`Confirme todos os ${qtdEsperada} colaborador(es) antes de avançar.`, true);
            return;
        }

        irParaSubstep3(2);
    }

    function voltarParaSubstep3Remanejamento() {
        irParaSubstep3(1);
    }

    async function garantirAprovadoresHoraExtraCarregados(usuarioIdPreSelecionado = "") {
        const sel = document.getElementById("prog-he-select-autorizador");
        if (!sel) return;

        try {
            const res = await fetch("/api/aprovadores-hora-extra", { cache: "no-store" });
            const d = await res.json();
            if (d.sucesso) {
                progAprovadoresHoraExtra = d.aprovadores || [];
            }
        } catch (_) {}

        const valorAtual = usuarioIdPreSelecionado || sel.value || "";
        sel.innerHTML = '<option value="">Selecione o gestor aprovador...</option>' +
            progAprovadoresHoraExtra.map(ap =>
                `<option value="${_escaparHtmlProg(ap.usuario_id)}" data-nome="${_escaparHtmlProg(ap.nome)}">${_escaparHtmlProg(ap.label)}</option>`
            ).join("");

        if (valorAtual) {
            sel.value = String(valorAtual);
        }
    }

    async function aoMudarHouveHoraExtra() {
        const val = document.querySelector('input[name="prog_houve_he"]:checked')?.value || "NAO";
        const boxHE = document.getElementById("prog-box-hora-extra");
        if (val === "SIM") {
            await garantirAprovadoresHoraExtraCarregados();
            if (boxHE) boxHE.style.display = "block";
            renderizarCardsHorasExtras();
        } else {
            if (boxHE) boxHE.style.display = "none";
        }
        recalcularIndicadoresProgramacao();
    }

    function renderizarCardsHorasExtras(justificativasPrevias = null) {
        const container = document.getElementById("container-cards-horas-extras");
        if (!container) return;

        const qtd = Math.min(15, Math.max(1, parseInt(document.getElementById("prog-qtd-horas-extras")?.value || "1", 10)));
        const optionsJustHtml = OPCOES_JUSTIFICATIVA_RECEBIMENTO_HE
            .map((op, idx) => `<option value="${_escaparHtmlProg(op)}" ${idx === 0 ? "selected" : ""}>${_escaparHtmlProg(op)}</option>`)
            .join("");

        container.innerHTML = Array.from({ length: qtd }, (_, i) => {
            const num = String(i + 1).padStart(2, "0");
            return `
                <div style="background:#ffffff; border:1px solid #bfdbfe; border-radius:12px; padding:12px 14px;">
                    <div class="prog-field">
                        <label for="sel-just-he-item-${i}" style="color:#1e3a8a; font-weight:800;">
                            Justificativa Solicitação HE ${num} *
                        </label>
                        <select id="sel-just-he-item-${i}" class="prog-input-pill prog-control-h" onchange="limparErroCampo(this); aoMudarSelectJustHEItem(${i})">
                            ${optionsJustHtml}
                        </select>
                    </div>
                    <div id="outro-wrap-he-item-${i}" style="display:none; margin-top:8px;">
                        <textarea
                            id="outro-txt-he-item-${i}"
                            class="textarea-control"
                            style="min-height:66px;"
                            placeholder="Descreva o motivo da solicitação de Hora Extra ${num} (mínimo 10 caracteres)..."
                            oninput="limparErroCampo(this)"
                        ></textarea>
                    </div>
                </div>
            `;
        }).join("");

        if (Array.isArray(justificativasPrevias)) {
            justificativasPrevias.forEach((it, i) => {
                const selEl = document.getElementById(`sel-just-he-item-${i}`);
                if (!selEl) return;
                const jTxt = String(it.justificativa || "");
                if (jTxt.startsWith("Outro:")) {
                    selEl.value = "Outro";
                    aoMudarSelectJustHEItem(i);
                    const txtEl = document.getElementById(`outro-txt-he-item-${i}`);
                    if (txtEl) txtEl.value = jTxt.replace(/^Outro:\s*/i, "");
                } else if (OPCOES_JUSTIFICATIVA_RECEBIMENTO_HE.includes(jTxt)) {
                    selEl.value = jTxt;
                }
            });
        }

        recalcularIndicadoresProgramacao();
    }

    function aoMudarSelectJustHEItem(idx) {
        const val = document.getElementById(`sel-just-he-item-${idx}`)?.value || "";
        const wrapOutro = document.getElementById(`outro-wrap-he-item-${idx}`);
        if (wrapOutro) {
            wrapOutro.style.display = val === "Outro" ? "block" : "none";
        }
    }

    function obterDadosHoraExtraStep3() {
        const houveHE = document.querySelector('input[name="prog_houve_he"]:checked')?.value || "NAO";
        if (houveHE !== "SIM") return { ativo: false, quantidade: 0, itens: [] };

        const selAut = document.getElementById("prog-he-select-autorizador");
        const usuarioIdStr = (selAut?.value || "").trim();
        if (!usuarioIdStr) {
            return { ativo: true, campo_erro: "prog-he-select-autorizador", erro: "Selecione para qual gestor você deseja solicitar a Hora Extra." };
        }
        const optSelecionada = selAut.options[selAut.selectedIndex];
        const nomeAut = optSelecionada?.getAttribute("data-nome") || optSelecionada?.text || "";

        const qtd = Math.min(15, Math.max(1, parseInt(document.getElementById("prog-qtd-horas-extras")?.value || "1", 10)));
        const itens = [];

        for (let i = 0; i < qtd; i++) {
            const num = String(i + 1).padStart(2, "0");
            const selJust = document.getElementById(`sel-just-he-item-${i}`);
            const justSel = selJust?.value || "Selecionar justificativa";
            if (!justSel || justSel === "Selecionar justificativa") {
                return { ativo: true, campo_erro: `sel-just-he-item-${i}`, erro: `Hora Extra ${num}: escolha uma justificativa válida antes de continuar.` };
            }
            let justFinal = justSel;
            if (justSel === "Outro") {
                const txtEl = document.getElementById(`outro-txt-he-item-${i}`);
                const txtOutro = (txtEl?.value || "").trim();
                if (txtOutro.length <= 10) {
                    return { ativo: true, campo_erro: `outro-txt-he-item-${i}`, erro: `Hora Extra ${num}: descreva o motivo 'Outro' com mais de 10 caracteres.` };
                }
                justFinal = `Outro: ${txtOutro}`;
            }
            itens.push({ numero: num, justificativa: justFinal });
        }

        return {
            ativo: true,
            aprovador_usuario_id: parseInt(usuarioIdStr, 10),
            autorizador: nomeAut,
            quantidade: qtd,
            itens,
        };
    }

    async function alternarVisaoProgramacao(modo) {
        const viewGerar = document.getElementById("view-prog-gerar");
        const viewConsultar = document.getElementById("view-prog-consultar");

        if (modo === "CONSULTAR") {
            viewGerar.style.display = "none";
            viewConsultar.style.display = "block";
            _ultimoHashBentoProg = "";
            await carregarBentoRelatoriosProg(false);
        } else {
            viewConsultar.style.display = "none";
            viewGerar.style.display = "block";
            resetarWizardProgramacao();
            await carregarContextoProgramacao(true);
        }
    }

    async function inicializarProgramacaoAssistencial() {
        await alternarVisaoProgramacao("GERAR");
    }

    function limparCamposFormularioProgramacao() {
        limparTodosErrosCampos();
        progEnfermeirosSelecionados = [];
        renderizarEnfermeirosSelecionados();

        const idsZerarTexto = ["prog-busca-enfermeiro", "prog-aux-12h", "prog-leitos-fisicos", "prog-observacao"];
        idsZerarTexto.forEach(id => {
            const el = document.getElementById(id);
            if (el) el.value = "";
        });

        const idsZerarZero = ["prog-aux-6h-manha", "prog-aux-6h-tarde", "prog-leitos-bloqueados"];
        idsZerarZero.forEach(id => {
            const el = document.getElementById(id);
            if (el) el.value = "0";
        });

        const inpQtdNovos = document.getElementById("prog-qtd-colab-novos");
        if (inpQtdNovos) inpQtdNovos.value = "1";
        const radioNaoNovos = document.querySelector('input[name="prog_tem_novos"][value="0"]');
        if (radioNaoNovos) radioNaoNovos.checked = true;
        aoMudarTemColabNovos();

        progRemanejamentosLista = [];
        renderizarListaRemanejamentos();
        renderizarBannerMovimentacoesIntegradas();
        voltarEscolhaTipoRemanejamento();

        const radioSemRem = document.querySelector('input[name="prog_houve_remanejamento"][value="NAO"]');
        if (radioSemRem) radioSemRem.checked = true;
        aoMudarHouveRemanejamento();

        const selAut = document.getElementById("prog-he-select-autorizador");
        if (selAut) selAut.value = "";
        const inpQtdHE = document.getElementById("prog-qtd-horas-extras");
        if (inpQtdHE) inpQtdHE.value = "1";

        const radioSemHE = document.querySelector('input[name="prog_houve_he"][value="NAO"]');
        if (radioSemHE) radioSemHE.checked = true;
        aoMudarHouveHoraExtra();

        atualizarTotalAuxiliaresStep2();
        atualizarPreviewObservacaoResumo();
    }

    function resetarWizardProgramacao() {
        progTurnoAtual = "";
        document.getElementById("btn-turno-pendente")?.classList.add("active");
        document.getElementById("btn-turno-diurno")?.classList.remove("active");
        document.getElementById("btn-turno-noturno")?.classList.remove("active");
        const bannerEd = document.getElementById("prog-banner-edicao");
        if (bannerEd) bannerEd.style.display = "none";

        const filtroUn = document.getElementById("prog-filtro-unidade");
        if (filtroUn) filtroUn.value = "";

        limparCamposFormularioProgramacao();
        irParaSubstep3(1);
        irParaStepProgramacao(1, true);
    }

    function validarStepProgramacao(step) {
        limparTodosErrosCampos();

        if (step === 1) {
            const selUnidade = document.getElementById("prog-select-unidade");
            const inpData = document.getElementById("prog-data");
            if (!selUnidade?.value) {
                marcarErroCampo(selUnidade);
                mostrarToast("Selecione a unidade antes de continuar.", true);
                return false;
            }
            if (!inpData?.value) {
                marcarErroCampo(inpData);
                mostrarToast("Selecione a data antes de continuar.", true);
                return false;
            }
            if (!progTurnoAtual || (progTurnoAtual !== "DIURNO" && progTurnoAtual !== "NOTURNO")) {
                marcarErroCampo("prog-turno-group");
                mostrarToast("Escolha um turno (Diurno ou Noturno) antes de prosseguir.", true);
                return false;
            }
            return true;
        }

        if (step === 2) {
            const qtdProg = obterTotalAuxiliaresStep2();
            const inp12 = document.getElementById("prog-aux-12h");
            const inpEnf = document.getElementById("prog-busca-enfermeiro");
            const inpLeitos = document.getElementById("prog-leitos-fisicos");
            const inpBloq = document.getElementById("prog-leitos-bloqueados");

            const leitosFisicos = parseInt(inpLeitos?.value || "0", 10);
            const leitosBloq = parseInt(inpBloq?.value || "0", 10);

            if (progEnfermeirosSelecionados.length === 0) {
                marcarErroCampo(inpEnf);
                mostrarToast("Selecione pelo menos um(a) Enfermeiro(a) pelo crachá.", true);
                return false;
            }
            if (qtdProg < 1) {
                marcarErroCampo(inp12);
                mostrarToast("Informe a quantidade de Aux/Téc. Enfermagem (12h ou 6h).", true);
                return false;
            }
            if (leitosFisicos < 1) {
                marcarErroCampo(inpLeitos);
                mostrarToast("Informe a quantidade de leitos disponíveis.", true);
                return false;
            }
            if (leitosBloq < 0 || leitosBloq > leitosFisicos) {
                marcarErroCampo(inpBloq);
                mostrarToast("Leitos bloqueados não pode exceder os leitos disponíveis.", true);
                return false;
            }

            const infoNovos = obterDetalheColabNovos();
            if (infoNovos.tem_novos) {
                if (!infoNovos.lista.length) {
                    marcarErroCampo("prog-qtd-colab-novos");
                    mostrarToast("Informe a quantidade de colaboradores novos.", true);
                    return false;
                }
                const incompleto = infoNovos.lista.find(item => item.pacientes < 1);
                if (incompleto) {
                    marcarErroCampo(incompleto.input_id);
                    mostrarToast(`Informe a quantidade de pacientes do Colaborador Novo ${String(incompleto.colaborador).padStart(2, "0")}.`, true);
                    return false;
                }
            }

            return true;
        }

        if (step === 3) {
            const heData = obterDadosHoraExtraStep3();
            if (heData.erro) {
                if (heData.campo_erro) marcarErroCampo(heData.campo_erro);
                mostrarToast(heData.erro, true);
                return false;
            }

            const qtdProg = obterTotalAuxiliaresStep2();
            const emp = progRemanejamentosLista.filter(r => r.tipo === "EMPRESTIMO").reduce((a, b) => a + b.quantidade, 0);
            const rec = progRemanejamentosLista.filter(r => r.tipo === "RECEBIMENTO").reduce((a, b) => a + b.quantidade, 0);
            if ((qtdProg - emp + rec) < 1) {
                mostrarToast("O total do Quadro de Colaboradores não pode ser menor que 1.", true);
                return false;
            }
            return true;
        }

        return true;
    }

    function avancarStepProgramacao(stepOrigem) {
        if (!validarStepProgramacao(stepOrigem)) return;
        irParaStepProgramacao(stepOrigem + 1, true);
    }

    function irParaStepProgramacao(destino, pularValidacao = false) {
        if (!pularValidacao && destino > progStepAtual) {
            for (let s = progStepAtual; s < destino; s++) {
                if (!validarStepProgramacao(s)) return;
            }
        }

        progStepAtual = destino;
        for (let i = 1; i <= 4; i++) {
            const pane = document.getElementById(`prog-step-${i}`);
            if (pane) pane.style.display = (i === destino) ? "block" : "none";
        }

        const meta = PROG_STEPS_META[destino] || PROG_STEPS_META[1];
        _setTextSafe("lbl-prog-step-titulo", meta.titulo);
        _setTextSafe("lbl-prog-step-pct", `${meta.pct}% concluído`);
        const barraFill = document.getElementById("barra-prog-step-fill");
        if (barraFill) barraFill.style.width = `${meta.pct}%`;

        if (destino === 3) {
            irParaSubstep3(1);
        } else if (destino === 4) {
            atualizarResumoCabecalhoStep4();
            recalcularIndicadoresProgramacao();
            atualizarPreviewObservacaoResumo();
        }
    }

    function atualizarResumoCabecalhoStep4() {
        const selUnidade = document.getElementById("prog-select-unidade");
        const unidade = (selUnidade && selUnidade.value) ? selUnidade.value : "--";
        const dataIso = document.getElementById("prog-data")?.value || "";
        const dataBr = dataIso ? dataIso.split("-").reverse().join("/") : "--";
        const enfTexto = progEnfermeirosSelecionados.length
            ? progEnfermeirosSelecionados.map(e => `${e.cracha} - ${e.nome}`).join(" | ")
            : "--";

        _setTextSafe("resumo-unidade-nome", unidade);
        _setTextSafe("resumo-data-turno", `${dataBr} • ${progTurnoAtual || "--"}`);
        _setTextSafe("resumo-enfermeiros-nomes", enfTexto);

        const boxNovos = document.getElementById("resumo-box-novos");
        const cardsNovosEl = document.getElementById("resumo-novos-cards");
        const infoNovos = obterDetalheColabNovos();
        if (boxNovos && cardsNovosEl) {
            if (infoNovos.tem_novos && infoNovos.lista.length) {
                _setTextSafe(
                    "resumo-novos-titulo",
                    `Colaboradores Novos (${infoNovos.lista.length} colab. • ${infoNovos.total_pacientes} pacientes)`
                );
                cardsNovosEl.innerHTML = infoNovos.lista
                    .map(c => `
                        <span style="display:inline-flex; align-items:center; gap:6px; padding:5px 11px; border-radius:999px; background:#ecfdf5; border:1px solid #a7f3d0; font-size:0.78rem; font-weight:700; color:#065f46;">
                            Colaborador Novo ${String(c.colaborador).padStart(2, "0")}: <strong>${c.pacientes} pac.</strong>
                        </span>
                    `)
                    .join("");
                boxNovos.style.display = "block";
            } else {
                boxNovos.style.display = "none";
            }
        }

        const boxExtra = document.getElementById("resumo-box-cobertura-extra");
        const extraEl = document.getElementById("resumo-cobertura-extra-texto");
        if (boxExtra && extraEl) {
            const blocosHtml = [];

            if (progRemanejamentosLista.length) {
                blocosHtml.push(
                    progRemanejamentosLista
                        .map(r => {
                            const tipoLbl = r.tipo === "EMPRESTIMO" ? "Empréstimo (-)" : "Recebimento (+)";
                            const tagInt = r.origem_integrada ? " • [Pré-acordado na Integrada]" : "";
                            return `<div><strong>${tipoLbl} (${r.quantidade} colab.):</strong> ${_escaparHtmlProg(r.unidade_contraparte)}${tagInt} ${r.justificativa ? `— <em>${_escaparHtmlProg(r.justificativa)}</em>` : ""}</div>`;
                        })
                        .join("")
                );
            }

            const heInfo = obterDadosHoraExtraStep3();
            if (heInfo.ativo && !heInfo.erro) {
                const itensHeStr = heInfo.itens.map(it => `Solicitação ${it.numero}: ${_escaparHtmlProg(it.justificativa)}`).join(" • ");
                blocosHtml.push(
                    `<div style="margin-top:${blocosHtml.length ? "6px" : "0"};"><strong>Solicitação de Hora Extra (${heInfo.quantidade} func.):</strong> Enviada para <strong>${_escaparHtmlProg(heInfo.autorizador)}</strong> — <em>${itensHeStr}</em></div>`
                );
            }

            if (blocosHtml.length) {
                extraEl.innerHTML = blocosHtml.join("");
                boxExtra.style.display = "block";
            } else {
                boxExtra.style.display = "none";
            }
        }
    }

    function selecionarTurnoProgramacao(turno, recarregarContexto = true) {
        limparErroCampo("prog-turno-group");
        progTurnoAtual = (turno || "").trim().toUpperCase();
        document.getElementById("btn-turno-pendente")?.classList.toggle("active", progTurnoAtual === "");
        document.getElementById("btn-turno-diurno")?.classList.toggle("active", progTurnoAtual === "DIURNO");
        document.getElementById("btn-turno-noturno")?.classList.toggle("active", progTurnoAtual === "NOTURNO");

        if (recarregarContexto && (progTurnoAtual === "DIURNO" || progTurnoAtual === "NOTURNO")) {
            carregarContextoProgramacao();
        } else if (progTurnoAtual === "") {
            const bannerEd = document.getElementById("prog-banner-edicao");
            if (bannerEd) bannerEd.style.display = "none";
        }
    }

    function buscarEnfermeiroProgDebounced() {
        clearTimeout(timerBuscaEnfermeiroProg);
        const termo = (document.getElementById("prog-busca-enfermeiro")?.value || "").trim();
        const box = document.getElementById("prog-resultados-enfermeiro");
        if (!box) return;

        if (termo.length < 2) {
            box.style.display = "none";
            return;
        }

        timerBuscaEnfermeiroProg = setTimeout(async () => {
            try {
                const res = await fetch(`/api/colaboradores/buscar?q=${encodeURIComponent(termo)}`, { cache: "no-store" });
                const d = await res.json();
                const colabs = (d.colaboradores || []).filter(
                    c => !progEnfermeirosSelecionados.some(sel => sel.id === c.id)
                );

                if (!colabs.length) {
                    box.innerHTML = '<div class="prog-autocomplete-item"><span>Nenhum colaborador encontrado.</span></div>';
                } else {
                    box.innerHTML = colabs.map(c => `
                        <div class="prog-autocomplete-item" onclick='selecionarEnfermeiroProg(${JSON.stringify(c)})'>
                            <strong>${_escaparHtmlProg(c.cracha)} — ${_escaparHtmlProg(c.nome)}</strong>
                            <span>${_escaparHtmlProg(c.codigo_cc)} - ${_escaparHtmlProg(c.centro_custo)}</span>
                        </div>
                    `).join("");
                }
                box.style.display = "block";
            } catch (err) {
                box.style.display = "none";
            }
        }, 250);
    }

    function selecionarEnfermeiroProg(colab) {
        if (!colab || progEnfermeirosSelecionados.some(e => e.id === colab.id)) return;
        progEnfermeirosSelecionados.push({
            id: colab.id,
            cracha: colab.cracha,
            nome: colab.nome,
            centro_custo: colab.centro_custo || "",
        });
        document.getElementById("prog-busca-enfermeiro").value = "";
        limparErroCampo("prog-busca-enfermeiro");
        document.getElementById("prog-resultados-enfermeiro").style.display = "none";
        renderizarEnfermeirosSelecionados();
    }

    function removerEnfermeiroProg(id) {
        progEnfermeirosSelecionados = progEnfermeirosSelecionados.filter(e => e.id !== id);
        renderizarEnfermeirosSelecionados();
    }

    function renderizarEnfermeirosSelecionados() {
        const container = document.getElementById("prog-lista-enfermeiros");
        if (!container) return;
        if (!progEnfermeirosSelecionados.length) {
            container.innerHTML = "";
            return;
        }
        container.innerHTML = progEnfermeirosSelecionados.map(e => `
            <div class="prog-enf-chip">
                <div>
                    <strong>${_escaparHtmlProg(e.cracha)} — ${_escaparHtmlProg(e.nome)}</strong>
                    ${e.centro_custo ? `<span>${_escaparHtmlProg(e.centro_custo)}</span>` : ""}
                </div>
                <button type="button" onclick="removerEnfermeiroProg(${Number(e.id)})" title="Remover">×</button>
            </div>
        `).join("");
    }

    document.addEventListener("click", (e) => {
        const wrap = document.querySelector(".prog-autocomplete-wrap");
        const box = document.getElementById("prog-resultados-enfermeiro");
        if (wrap && box && !wrap.contains(e.target)) {
            box.style.display = "none";
        }
    });

    function filtrarSelectUnidadesProg() {
        const sel = document.getElementById("prog-select-unidade");
        const atual = sel.value;
        const termo = (document.getElementById("prog-filtro-unidade")?.value || "").toLowerCase().trim();
        const filtradas = termo
            ? progTodasUnidadesCenso.filter(u => u.nome_unidade.toLowerCase().includes(termo))
            : progTodasUnidadesCenso;

        sel.innerHTML = filtradas
            .map(u => `<option value="${_escaparHtmlProg(u.nome_unidade)}">${_escaparHtmlProg(u.nome_unidade)}</option>`)
            .join("");

        if (atual && filtradas.some(u => u.nome_unidade === atual)) {
            sel.value = atual;
        } else if (filtradas.length) {
            sel.value = filtradas[0].nome_unidade;
            carregarContextoProgramacao();
        }
    }

    async function carregarContextoProgramacao(forcarLimpeza = false) {
        const selUnidade = document.getElementById("prog-select-unidade");
        const inpData = document.getElementById("prog-data");
        if (!selUnidade || !inpData) return;

        const nomeUnidade = selUnidade.value || "";
        const dataVal = inpData.value || "";

        const unidadeCache = progTodasUnidadesCenso.find(u => u.nome_unidade === nomeUnidade);
        if (unidadeCache) {
            progPacientesInternadosAtual = Number(unidadeCache.qtd_internacao || 0);
            _setTextSafe("lbl-prog-censo-sync", `Censo MV: ${progPacientesInternadosAtual} internados`);
            recalcularIndicadoresProgramacao();
        }

        if (_abortControllerProgCtx) {
            _abortControllerProgCtx.abort();
        }
        _abortControllerProgCtx = new AbortController();
        const { signal } = _abortControllerProgCtx;

        const params = new URLSearchParams();
        if (nomeUnidade) params.set("nome_unidade", nomeUnidade);
        if (dataVal) params.set("data", dataVal);
        if (progTurnoAtual) params.set("turno", progTurnoAtual);

        try {
            const res = await fetch(`/api/programacao-assistencial/contexto?${params.toString()}`, {
                cache: "no-store",
                signal,
            });
            const d = await res.json();
            if (!d.sucesso) {
                _setTextSafe("lbl-prog-censo-sync", "Censo: indisponível");
                mostrarToast(d.mensagem || "Erro ao carregar unidade.", true);
                return;
            }

            progTodasUnidadesCenso = d.unidades || [];

            if (progTodasUnidadesCenso.length) {
                const valorAntes = selUnidade.value;
                const filtroTexto = (document.getElementById("prog-filtro-unidade")?.value || "").toLowerCase().trim();
                const listaRender = filtroTexto
                    ? progTodasUnidadesCenso.filter(u => u.nome_unidade.toLowerCase().includes(filtroTexto))
                    : progTodasUnidadesCenso;

                selUnidade.innerHTML = listaRender
                    .map(u => `<option value="${_escaparHtmlProg(u.nome_unidade)}">${_escaparHtmlProg(u.nome_unidade)}</option>`)
                    .join("");

                if (valorAntes && listaRender.some(u => u.nome_unidade === valorAntes)) {
                    selUnidade.value = valorAntes;
                } else if (d.unidade_selecionada && listaRender.some(u => u.nome_unidade === d.unidade_selecionada)) {
                    selUnidade.value = d.unidade_selecionada;
                } else if (listaRender.length) {
                    selUnidade.value = listaRender[0].nome_unidade;
                }
            }

            if (!inpData.value && d.data_padrao) {
                inpData.value = d.data_padrao;
            }

            const censo = d.censo || {};
            progPacientesInternadosAtual = Number(censo.qtd_internacao || 0);
            _setTextSafe(
                "lbl-prog-censo-sync",
                censo.atualizado_em
                    ? `Censo MV: ${progPacientesInternadosAtual} internados (${censo.atualizado_em})`
                    : `Censo MV: ${progPacientesInternadosAtual} internados`
            );

            const leitosCadastrados = Number(
                d.leitos_fisicos_cadastrados ?? d.leitos_fisicos_sugeridos ?? 0
            );
            const inpLeitosFisicos = document.getElementById("prog-leitos-fisicos");

            const bannerEdicao = document.getElementById("prog-banner-edicao");
            if (progTurnoAtual && d.programacao_existente) {
                const pe = d.programacao_existente;
                const parsedObs = _parsearBlocosObservacaoSalva(pe.observacao || "");

                progEnfermeirosSelecionados = parsedObs.enfermeirosLista || [];
                renderizarEnfermeirosSelecionados();

                document.getElementById("prog-aux-12h").value = pe.eh_rascunho ? "" : (pe.qtd_aux_12h ?? pe.qtd_colaboradores_programados);
                document.getElementById("prog-aux-6h-manha").value = pe.qtd_aux_6h_manha ?? 0;
                document.getElementById("prog-aux-6h-tarde").value = pe.qtd_aux_6h_tarde ?? 0;
                atualizarTotalAuxiliaresStep2();

                const radioNovos = document.querySelector(`input[name="prog_tem_novos"][value="${pe.tem_colaboradores_novos ? "1" : "0"}"]`);
                if (radioNovos) radioNovos.checked = true;
                aoMudarTemColabNovos();
                if (pe.tem_colaboradores_novos && pe.detalhe_colaboradores_novos?.length) {
                    document.getElementById("prog-qtd-colab-novos").value = pe.detalhe_colaboradores_novos.length;
                    renderizarCamposColabNovos(pe.detalhe_colaboradores_novos.map(x => x.pacientes));
                }

                if (inpLeitosFisicos) inpLeitosFisicos.value = pe.leitos_fisicos || leitosCadastrados || "";
                document.getElementById("prog-leitos-bloqueados").value = pe.leitos_bloqueados || 0;
                document.getElementById("prog-observacao").value = parsedObs.obsLivre.join("\n");
                atualizarPreviewObservacaoResumo();

                progRemanejamentosLista = (pe.remanejamentos || []).map((r, rIdx) => ({
                    card_idx: rIdx,
                    colaborador_num: String(rIdx + 1).padStart(2, "0"),
                    tipo: r.tipo,
                    quantidade: r.quantidade,
                    unidade_contraparte: r.unidade_contraparte,
                    justificativa: r.justificativa || "",
                    origem_integrada: Boolean(r.origem_integrada),
                }));

                const temProprios = progRemanejamentosLista.some(r => !r.origem_integrada);
                const radioRem = document.querySelector(`input[name="prog_houve_remanejamento"][value="${temProprios ? "SIM" : "NAO"}"]`);
                if (radioRem) radioRem.checked = true;
                aoMudarHouveRemanejamento();
                renderizarBannerMovimentacoesIntegradas();

                const solHe = pe.solicitacao_hora_extra;
                if (solHe && solHe.qtd_horas_extras > 0) {
                    const radioSimHE = document.querySelector('input[name="prog_houve_he"][value="SIM"]');
                    if (radioSimHE) radioSimHE.checked = true;
                    const inpQtdHE = document.getElementById("prog-qtd-horas-extras");
                    if (inpQtdHE) inpQtdHE.value = solHe.qtd_horas_extras;
                    await garantirAprovadoresHoraExtraCarregados(solHe.aprovador_usuario_id || "");
                    const boxHE = document.getElementById("prog-box-hora-extra");
                    if (boxHE) boxHE.style.display = "block";
                    renderizarCardsHorasExtras(solHe.justificativas || []);
                } else {
                    const radioNaoHE = document.querySelector('input[name="prog_houve_he"][value="NAO"]');
                    if (radioNaoHE) radioNaoHE.checked = true;
                    await aoMudarHouveHoraExtra();
                }

                if (bannerEdicao) {
                    bannerEdicao.style.display = "block";
                    if (pe.eh_rascunho) {
                        _setTextSafe(
                            "lbl-prog-banner-edicao",
                            `Rascunho pré-preenchido via movimentação integrada (${progRemanejamentosLista.length} registro(s) já vinculado(s)). Complete sua equipe e salve.`
                        );
                    } else {
                        _setTextSafe(
                            "lbl-prog-banner-edicao",
                            `Relatório ${progTurnoAtual} já salvo (${pe.atualizado_em}). Salvar irá atualizar e sobrescrever este turno.`
                        );
                    }
                }
            } else {
                if (forcarLimpeza || progTurnoAtual) {
                    limparCamposFormularioProgramacao();
                }
                if (inpLeitosFisicos && leitosCadastrados > 0) {
                    inpLeitosFisicos.value = leitosCadastrados;
                    limparErroCampo(inpLeitosFisicos);
                }
                if (bannerEdicao) bannerEdicao.style.display = "none";
            }

            renderizarListaRemanejamentos();
            recalcularIndicadoresProgramacao();
            if (progStepAtual === 4) atualizarResumoCabecalhoStep4();
        } catch (err) {
            if (err.name === "AbortError") return;
            mostrarToast("Falha ao carregar Programação Assistencial.", true);
        }
    }

    function removerRemanejamentoLista(idx) {
        const item = progRemanejamentosLista[idx];
        if (!item) return;
        if (item.origem_integrada) {
            mostrarToast("Este remanejamento foi lançado pela unidade contraparte e só pode ser alterado por ela.", true);
            return;
        }
        progRemanejamentosLista.splice(idx, 1);
        renderizarListaRemanejamentos();
        recalcularIndicadoresProgramacao();
    }

    function renderizarListaRemanejamentos() {
        const wrap = document.getElementById("prog-lista-remanejamentos-wrap");
        const listEl = document.getElementById("prog-lista-remanejamentos");
        if (!wrap || !listEl) return;

        if (!progRemanejamentosLista.length) {
            wrap.style.display = "none";
            listEl.innerHTML = "";
            return;
        }

        wrap.style.display = "block";
        listEl.innerHTML = progRemanejamentosLista.map((r, idx) => {
            const isEmp = r.tipo === "EMPRESTIMO";
            const badgeOrigem = r.origem_integrada
                ? `<span style="display:inline-block; margin-left:6px; padding:2px 7px; border-radius:999px; background:#dbeafe; color:#1e40af; font-size:0.68rem; font-weight:800;">Integrada</span>`
                : "";
            const btnDelHtml = r.origem_integrada
                ? `<span style="font-size:0.7rem; font-weight:700; color:#64748b; padding:0 6px;">Automático</span>`
                : `<button type="button" class="prog-btn-del" onclick="removerRemanejamentoLista(${idx})" title="Remover movimentação">
                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1">
                            <polyline points="3 6 5 6 21 6"></polyline>
                            <path d="M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6"></path>
                        </svg>
                   </button>`;

            return `
                <div class="prog-rem-row ${isEmp ? "row-out" : "row-in"}">
                    <div class="prog-rem-row-left">
                        <span class="prog-rem-tag ${isEmp ? "tag-out" : "tag-in"}">
                            ${isEmp ? `↗ EMPRÉSTIMO (-${r.quantidade})` : `↙ RECEBIMENTO (+${r.quantidade})`}
                        </span>
                        <div class="prog-rem-dest">
                            <strong>${isEmp ? "Destino" : "Origem"}:</strong> ${_escaparHtmlProg(r.unidade_contraparte)} ${badgeOrigem}
                            ${r.justificativa ? `<span style="display:block; font-size:0.75rem; color:#64748b;">Motivo: ${_escaparHtmlProg(r.justificativa)}</span>` : ""}
                        </div>
                    </div>
                    ${btnDelHtml}
                </div>
            `;
        }).join("");
    }

    function recalcularIndicadoresProgramacao() {
        const qtd12h = Math.max(0, parseInt(document.getElementById("prog-aux-12h")?.value || "0", 10));
        const qtd6m = Math.max(0, parseInt(document.getElementById("prog-aux-6h-manha")?.value || "0", 10));
        const qtd6t = Math.max(0, parseInt(document.getElementById("prog-aux-6h-tarde")?.value || "0", 10));
        const qtdProg = qtd12h + qtd6m + qtd6t;

        const leitosFisicos = Math.max(0, parseInt(document.getElementById("prog-leitos-fisicos")?.value || "0", 10));
        const leitosBloq = Math.max(0, parseInt(document.getElementById("prog-leitos-bloqueados")?.value || "0", 10));

        const emprestados = progRemanejamentosLista
            .filter(r => r.tipo === "EMPRESTIMO")
            .reduce((acc, r) => acc + r.quantidade, 0);
        const recebidos = progRemanejamentosLista
            .filter(r => r.tipo === "RECEBIMENTO")
            .reduce((acc, r) => acc + r.quantidade, 0);

        const houveHE = document.querySelector('input[name="prog_houve_he"]:checked')?.value === "SIM";
        const qtdHE = houveHE
            ? Math.min(15, Math.max(1, parseInt(document.getElementById("prog-qtd-horas-extras")?.value || "1", 10)))
            : 0;

        const efetivos = Math.max(0, qtdProg - emprestados + recebidos);
        const leitosOperacionais = Math.max(0, leitosFisicos - leitosBloq);
        const leitosVagos = Math.max(0, leitosOperacionais - progPacientesInternadosAtual);

        const taxaOcupacao = leitosOperacionais > 0
            ? (progPacientesInternadosAtual / leitosOperacionais) * 100
            : 0;
        const pacPorColab = efetivos > 0 ? (progPacientesInternadosAtual / efetivos) : 0;
        const leitosPorColab = efetivos > 0 ? (leitosOperacionais / efetivos) : 0;

        _setTextSafe("stat-prog-base", qtdProg);
        _setTextSafe("stat-prog-12h-val", `${qtd12h} ${qtd12h === 1 ? "colab." : "colabs."}`);
        _setTextSafe("stat-prog-6hm-val", `${qtd6m} ${qtd6m === 1 ? "colab." : "colabs."}`);
        _setTextSafe("stat-prog-6ht-val", `${qtd6t} ${qtd6t === 1 ? "colab." : "colabs."}`);

        _setTextSafe("stat-prog-emp", `-${emprestados}`);
        _setTextSafe("stat-prog-rec", `+${recebidos}`);
        _setTextSafe("stat-prog-efetivos", efetivos);
        _setTextSafe("stat-prog-he", qtdHE > 0 ? `${qtdHE} ped.` : "0");

        _setTextSafe("ind-leitos-fisicos", leitosFisicos);
        _setTextSafe("ind-pacientes-internados", progPacientesInternadosAtual);
        _setTextSafe("ind-leitos-vagos", leitosVagos);
        _setTextSafe("ind-taxa-ocupacao", `${formatarDecimalBR(taxaOcupacao)}%`);
        _setTextSafe("ind-pac-por-colab", formatarDecimalBR(pacPorColab));
        _setTextSafe("ind-leitos-por-colab", formatarDecimalBR(leitosPorColab));

        _setTextSafe(
            "lbl-ocupacao-detalhe",
            `${progPacientesInternadosAtual} pacientes / ${leitosOperacionais} leitos`
            + (leitosBloq > 0 ? ` (${leitosBloq} bloq.)` : "")
        );

        const pctBarra = Math.min(100, Math.max(0, taxaOcupacao));
        const barra = document.getElementById("barra-ocupacao-fill");
        if (barra) {
            barra.style.width = `${pctBarra}%`;
            barra.style.background = taxaOcupacao > 100 ? "#dc2626" : "#10b981";
        }
    }

    async function salvarProgramacaoAssistencial() {
        const nomeUnidade = document.getElementById("prog-select-unidade")?.value || "";
        const dataProg = document.getElementById("prog-data")?.value || "";
        const turnoSalvar = (progTurnoAtual || "").trim().toUpperCase();
        const qtd12h = Math.max(0, parseInt(document.getElementById("prog-aux-12h")?.value || "0", 10));
        const qtd6m = Math.max(0, parseInt(document.getElementById("prog-aux-6h-manha")?.value || "0", 10));
        const qtd6t = Math.max(0, parseInt(document.getElementById("prog-aux-6h-tarde")?.value || "0", 10));
        const qtdProg = qtd12h + qtd6m + qtd6t;
        const leitosFisicos = parseInt(document.getElementById("prog-leitos-fisicos")?.value || "0", 10);
        const leitosBloq = parseInt(document.getElementById("prog-leitos-bloqueados")?.value || "0", 10);
        const obsLivre = (document.getElementById("prog-observacao")?.value || "").trim();

        if (!nomeUnidade || !dataProg || (turnoSalvar !== "DIURNO" && turnoSalvar !== "NOTURNO") || qtdProg < 1 || leitosFisicos < 1) {
            mostrarToast("Preencha unidade, data, turno, Aux/Téc. Enfermagem e leitos.", true);
            return;
        }

        const heInfo = obterDadosHoraExtraStep3();
        if (heInfo.erro) {
            mostrarToast(heInfo.erro, true);
            return;
        }

        const enfResumo = progEnfermeirosSelecionados.length
            ? `Enfermeiro(a): ${progEnfermeirosSelecionados.map(e => `${e.cracha} - ${e.nome}`).join(", ")}`
            : "";
        const heResumo = heInfo.ativo
            ? `Solicitação Hora Extra (${heInfo.quantidade}) para ${heInfo.autorizador}: ${heInfo.itens.map(x => `Solicitação ${x.numero} - ${x.justificativa}`).join("; ")}`
            : "";
        const remResumo = progRemanejamentosLista.length
            ? `Movimentações: ${progRemanejamentosLista.map(r => `${r.tipo === "EMPRESTIMO" ? "Empréstimo" : "Recebimento"} (${r.quantidade} colab. • ${r.unidade_contraparte}) ${r.justificativa ? `- ${r.justificativa}` : ""}`).join("; ")}`
            : "";
        const obsAdicional = obsLivre ? `Obs: ${obsLivre}` : "";

        const observacaoFinal = [enfResumo, heResumo, remResumo, obsAdicional].filter(Boolean).join(" | ");
        const infoNovos = obterDetalheColabNovos();

        const payloadHE = heInfo.ativo
            ? {
                ativo: true,
                aprovador_usuario_id: heInfo.aprovador_usuario_id,
                autorizador: heInfo.autorizador,
                quantidade: heInfo.quantidade,
                itens: heInfo.itens,
                justificativa: heInfo.itens.map(x => `Solicitação ${x.numero}: ${x.justificativa}`).join(" | "),
            }
            : { ativo: false };

        const btn = document.getElementById("btn-salvar-programacao");
        if (btn) {
            btn.disabled = true;
            btn.innerText = "Salvando...";
        }

        try {
            const res = await fetch("/api/programacao-assistencial", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    nome_unidade: nomeUnidade,
                    data_programacao: dataProg,
                    turno: turnoSalvar,
                    qtd_colaboradores_programados: qtdProg,
                    qtd_aux_12h: qtd12h,
                    qtd_aux_6h_manha: qtd6m,
                    qtd_aux_6h_tarde: qtd6t,
                    tem_colaboradores_novos: infoNovos.tem_novos,
                    detalhe_colaboradores_novos: infoNovos.lista,
                    leitos_fisicos: leitosFisicos,
                    leitos_bloqueados: leitosBloq,
                    remanejamentos: progRemanejamentosLista,
                    hora_extra: payloadHE,
                    enfermeiros: progEnfermeirosSelecionados,
                    observacao: observacaoFinal,
                }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                limparCamposFormularioProgramacao();
                const filtroTurno = document.getElementById("filtro-bento-turno");
                if (filtroTurno) filtroTurno.value = "TODOS";
                await alternarVisaoProgramacao("CONSULTAR");
            }
        } catch (err) {
            mostrarToast("Erro ao salvar relatório.", true);
        } finally {
            if (btn) {
                btn.disabled = false;
                btn.innerText = "Salvar Relatório";
            }
        }
    }

    function togglePastaDataProg(dataChave) {
        if (pastasAbertasProg.has(dataChave)) {
            pastasAbertasProg.delete(dataChave);
        } else {
            pastasAbertasProg.add(dataChave);
        }
        filtrarBentoRelatoriosProg();
    }

    async function carregarBentoRelatoriosProg(silencioso = false) {
        const grid = document.getElementById("grid-bento-relatorios-prog");
        if (!grid) return;

        if (!silencioso) {
            grid.innerHTML = '<div style="text-align:center; color:#64748b; padding:28px;">Carregando relatórios...</div>';
        }

        try {
            const res = await fetch("/api/programacao-assistencial/historico", { cache: "no-store" });
            const d = await res.json();
            if (!d.sucesso) {
                if (!silencioso) {
                    grid.innerHTML = `<div style="text-align:center; color:#dc2626; padding:24px;">${_escaparHtmlProg(d.mensagem)}</div>`;
                }
                return;
            }
            const novosRelatorios = d.relatorios || [];
            const novoHash = JSON.stringify(novosRelatorios);
            if (silencioso && novoHash === _ultimoHashBentoProg) {
                return;
            }
            _ultimoHashBentoProg = novoHash;
            progRelatoriosAnterioresCache = novosRelatorios;
            filtrarBentoRelatoriosProg();
        } catch (err) {
            if (!silencioso) {
                grid.innerHTML = '<div style="text-align:center; color:#dc2626; padding:24px;">Erro ao carregar relatórios.</div>';
            }
        }
    }

    function filtrarBentoRelatoriosProg() {
        const termo = (document.getElementById("filtro-bento-relatorios")?.value || "").toLowerCase().trim();
        const turnoFiltro = (document.getElementById("filtro-bento-turno")?.value || "TODOS").toUpperCase();

        const lista = progRelatoriosAnterioresCache.filter(r => {
            const turnoItem = (r.turno || "").trim().toUpperCase();
            if (turnoFiltro !== "TODOS" && turnoItem !== turnoFiltro) return false;
            if (!termo) return true;
            return (
                r.data_br.toLowerCase().includes(termo) ||
                r.nome_unidade.toLowerCase().includes(termo) ||
                turnoItem.toLowerCase().includes(termo)
            );
        });

        renderizarBentoRelatoriosProg(lista, Boolean(termo || turnoFiltro !== "TODOS"));
    }

    function _renderizarSeloStatusSolHE(solHe) {
        if (!solHe) return "";
        const itens = Array.isArray(solHe.justificativas) ? solHe.justificativas : [];
        if (!itens.length) {
            const st = (solHe.status || "PENDENTE").toUpperCase();
            if (st === "APROVADA") {
                return `<span class="status-pill pill-analisada" style="justify-content:space-between; width:100%;"><span>Solicitação 01</span><strong>Aprovada</strong></span>`;
            }
            if (st === "RECUSADA") {
                return `<span class="status-pill pill-expirado" style="justify-content:space-between; width:100%;"><span>Solicitação 01</span><strong>Recusada</strong></span>`;
            }
            return `<span class="status-pill pill-pendente" style="justify-content:space-between; width:100%;"><span>Solicitação 01</span><strong>Em Análise</strong></span>`;
        }

        return `
            <div style="display:flex; flex-direction:column; gap:5px; width:100%;">
                ${itens.map((it, idx) => {
                    const num = String(it.numero || String(idx + 1).padStart(2, "0")).padStart(2, "0");
                    const stItem = (it.status || "PENDENTE").toUpperCase();
                    if (stItem === "APROVADA") {
                        return `<span class="status-pill pill-analisada" style="justify-content:space-between; width:100%;"><span>Solicitação ${_escaparHtmlProg(num)}</span><strong>Aprovada</strong></span>`;
                    }
                    if (stItem === "RECUSADA") {
                        return `<span class="status-pill pill-expirado" style="justify-content:space-between; width:100%;"><span>Solicitação ${_escaparHtmlProg(num)}</span><strong>Recusada</strong></span>`;
                    }
                    return `<span class="status-pill pill-pendente" style="justify-content:space-between; width:100%;"><span>Solicitação ${_escaparHtmlProg(num)}</span><strong>Em Análise</strong></span>`;
                }).join("")}
            </div>
        `;
    }

    function renderizarBentoRelatoriosProg(lista, temFiltroAtivo = false) {
        const grid = document.getElementById("grid-bento-relatorios-prog");
        if (!lista.length) {
            grid.innerHTML = '<div style="text-align:center; color:#64748b; padding:28px;">Nenhum relatório registrado até o momento.</div>';
            return;
        }

        const gruposPorData = new Map();
        lista.forEach((r) => {
            const chave = r.data_iso || r.data_br;
            if (!gruposPorData.has(chave)) {
                gruposPorData.set(chave, {
                    data_chave: chave,
                    data_br: r.data_br,
                    itens: []
                });
            }
            gruposPorData.get(chave).itens.push(r);
        });

        const listaPastas = Array.from(gruposPorData.values());

        if (primeiraCargaPastasProg && listaPastas.length > 0) {
            pastasAbertasProg.add(listaPastas[0].data_chave);
            primeiraCargaPastasProg = false;
        }

        grid.innerHTML = `
            <div class="pastas-datas-stack">
                ${listaPastas.map((pasta) => {
                    const aberta = temFiltroAtivo || pastasAbertasProg.has(pasta.data_chave);
                    const qtd = pasta.itens.length;
                    const qtdDiurno = pasta.itens.filter(i => (i.turno || "").trim().toUpperCase() === "DIURNO").length;
                    const qtdNoturno = pasta.itens.filter(i => (i.turno || "").trim().toUpperCase() === "NOTURNO").length;

                    const resumoTurnos = [
                        qtdDiurno ? `${qtdDiurno} Diurno` : "",
                        qtdNoturno ? `${qtdNoturno} Noturno` : ""
                    ].filter(Boolean).join(" • ");

                    const cardsHtml = pasta.itens.map((r) => {
                        const idxReal = progRelatoriosAnterioresCache.indexOf(r);
                        const turnoNorm = (r.turno || "DIURNO").trim().toUpperCase();
                        const isNoturno = turnoNorm === "NOTURNO";
                        const seloHeHtml = _renderizarSeloStatusSolHE(r.solicitacao_hora_extra);

                        return `
                            <div class="prog-bento-card" onclick="abrirModalDetalheRelatorioProg(${idxReal})">
                                <div class="prog-bento-top">
                                    <span class="prog-bento-date">${_escaparHtmlProg(r.data_br)}</span>
                                    <span class="prog-bento-turno ${isNoturno ? "turno-noturno" : "turno-diurno"}">${_escaparHtmlProg(turnoNorm)}</span>
                                </div>

                                <div class="prog-bento-unidade">${_escaparHtmlProg(r.nome_unidade)}</div>

                                ${seloHeHtml ? `<div>${seloHeHtml}</div>` : ""}

                                <div class="prog-bento-metrics">
                                    <div>
                                        <small>Quadro Colaboradores</small>
                                        <strong>${Number(r.qtd_efetivos)} colab.</strong>
                                    </div>
                                    <div>
                                        <small>Ocupação</small>
                                        <strong>${formatarDecimalBR(r.taxa_ocupacao)}%</strong>
                                    </div>
                                </div>

                                <div class="prog-bento-footer">
                                    <span>Clique para abrir o relatório</span>
                                    <span>→</span>
                                </div>
                            </div>
                        `;
                    }).join("");

                    return `
                        <div class="pasta-data-wrapper ${aberta ? "is-open" : ""}">
                            <div class="pasta-data-tab">
                                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
                                    <rect x="3" y="4" width="18" height="18" rx="2"></rect>
                                    <line x1="16" y1="2" x2="16" y2="6"></line>
                                    <line x1="8" y1="2" x2="8" y2="6"></line>
                                    <line x1="3" y1="10" x2="21" y2="10"></line>
                                </svg>
                                <span>${_escaparHtmlProg(pasta.data_br)}</span>
                            </div>

                            <div class="pasta-data-body">
                                <button type="button" class="pasta-data-header" onclick="togglePastaDataProg('${_escaparHtmlProg(pasta.data_chave)}')">
                                    <div class="pasta-header-left">
                                        <div class="pasta-folder-icon">
                                            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                                                <path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"></path>
                                            </svg>
                                        </div>
                                        <div>
                                            <div class="pasta-data-titulo">Relatórios de ${_escaparHtmlProg(pasta.data_br)}</div>
                                            <div class="pasta-data-sub">${_escaparHtmlProg(resumoTurnos || "Programação Assistencial")}</div>
                                        </div>
                                    </div>

                                    <div class="pasta-header-right">
                                        <span class="pasta-qtd-pill">${qtd} ${qtd === 1 ? "relatório" : "relatórios"}</span>
                                        <svg class="pasta-chevron" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4">
                                            <polyline points="6 9 12 15 18 9"></polyline>
                                        </svg>
                                    </div>
                                </button>

                                ${aberta ? `
                                    <div class="pasta-data-content">
                                        <div class="pasta-cards-grid">
                                            ${cardsHtml}
                                        </div>
                                    </div>
                                ` : ""}
                            </div>
                        </div>
                    `;
                }).join("")}
            </div>
        `;
    }

    function abrirModalDetalheRelatorioProg(idx) {
        const r = progRelatoriosAnterioresCache[idx];
        if (!r) return;

        const turnoNorm = (r.turno || "DIURNO").trim().toUpperCase();
        _setTextSafe("det-rel-titulo", `${r.nome_unidade} • ${r.data_br} (${turnoNorm})`);
        _setTextSafe("det-rel-subtitulo", `Registrado por ${r.gestor_nome} • Atualizado em ${r.atualizado_em}`);

        const parsedObs = _parsearBlocosObservacaoSalva(r.observacao);
        const solHe = r.solicitacao_hora_extra;

        let qtdHoraExtraSalva = solHe ? solHe.qtd_horas_extras : 0;
        if (!qtdHoraExtraSalva) {
            const mHe = (parsedObs.horaExtra || "").match(/Hora Extra\s*\((\d+)\)/i);
            if (mHe) qtdHoraExtraSalva = parseInt(mHe[1], 10);
        }

        const remHtml = (r.remanejamentos && r.remanejamentos.length)
            ? r.remanejamentos.map((rem) => {
                const isEmp = rem.tipo === "EMPRESTIMO";
                const tagInt = rem.origem_integrada
                    ? `<span style="margin-left:6px; padding:2px 7px; border-radius:999px; background:#dbeafe; color:#1e40af; font-size:0.68rem; font-weight:800;">Integrada</span>`
                    : "";
                return `
                    <div class="prog-rem-row ${isEmp ? "row-out" : "row-in"}">
                        <div class="prog-rem-row-left">
                            <span class="prog-rem-tag ${isEmp ? "tag-out" : "tag-in"}">
                                ${isEmp ? `↗ EMPRÉSTIMO (-${rem.quantidade})` : `↙ RECEBIMENTO (+${rem.quantidade})`}
                            </span>
                            <div class="prog-rem-dest">
                                <strong>${isEmp ? "Destino" : "Origem"}:</strong> ${_escaparHtmlProg(rem.unidade_contraparte)} ${tagInt}
                                ${rem.justificativa ? `<span style="display:block; font-size:0.75rem; color:#64748b;">Motivo: ${_escaparHtmlProg(rem.justificativa)}</span>` : ""}
                            </div>
                        </div>
                    </div>
                `;
            }).join("")
            : '<div style="font-size:0.83rem; color:#64748b;">Sem readequação registrada neste turno.</div>';

        const novosHtml = (r.tem_colaboradores_novos && r.detalhe_colaboradores_novos?.length)
            ? `<div style="margin-top: 12px; padding: 12px 14px; border-radius: 12px; background: #ffffff; border: 1px solid #a7f3d0;">
                   <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; color:#047857; margin-bottom:8px;">
                       Colaboradores Novos (${r.qtd_colaboradores_novos} colab. • ${r.pacientes_colaboradores_novos} pacientes)
                   </div>
                   <div style="display:flex; flex-wrap:wrap; gap:8px;">
                       ${r.detalhe_colaboradores_novos.map(c => `
                           <span style="display:inline-flex; align-items:center; gap:6px; padding:5px 11px; border-radius:999px; background:#ecfdf5; border:1px solid #a7f3d0; font-size:0.78rem; font-weight:700; color:#065f46;">
                               Colaborador Novo ${String(c.colaborador).padStart(2, "0")}: <strong>${c.pacientes} pac.</strong>
                           </span>
                       `).join("")}
                   </div>
               </div>`
            : "";

        let blocoSolicitacaoHeHtml = "";
        if (solHe) {
            const itensHe = Array.isArray(solHe.justificativas) ? solHe.justificativas : [];
            const qtdPend = itensHe.filter(i => (i.status || "PENDENTE") === "PENDENTE").length;
            const qtdAprov = itensHe.filter(i => i.status === "APROVADA").length;
            const qtdRec = itensHe.filter(i => i.status === "RECUSADA").length;

            const st = (solHe.status || "PENDENTE").toUpperCase();
            const isParcial = itensHe.length > 0 && qtdPend === 0 && qtdAprov > 0 && qtdRec > 0;
            const corBg = isParcial ? "#eff6ff" : (st === "APROVADA" ? "#f0fdf4" : (st === "RECUSADA" ? "#fef2f2" : "#fffbeb"));
            const corBorda = isParcial ? "#93c5fd" : (st === "APROVADA" ? "#86efac" : (st === "RECUSADA" ? "#fca5a5" : "#fcd34d"));
            const corTitulo = isParcial ? "#1e40af" : (st === "APROVADA" ? "#15803d" : (st === "RECUSADA" ? "#b91c1c" : "#b45309"));
            const statusLbl = isParcial
                ? `${qtdAprov} APROVADA • ${qtdRec} RECUSADA`
                : (st === "APROVADA" ? "APROVADA" : (st === "RECUSADA" ? "RECUSADA" : "EM ANÁLISE"));

            const itensDetalhadosHtml = itensHe.map((j, idxJ) => {
                const numItem = String(j.numero || String(idxJ + 1).padStart(2, "0")).padStart(2, "0");
                const stJ = (j.status || "PENDENTE").toUpperCase();
                const badgeJ = stJ === "APROVADA"
                    ? '<span class="status-pill pill-analisada">Aprovada</span>'
                    : (stJ === "RECUSADA"
                        ? '<span class="status-pill pill-expirado">Recusada</span>'
                        : '<span class="status-pill pill-pendente">Em Análise</span>');
                return `
                    <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:10px; padding:8px 12px; margin-top:6px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; font-size:0.8rem;">
                        <div>
                            <strong>Solicitação ${_escaparHtmlProg(numItem)} • ${_escaparHtmlProg(j.justificativa)}</strong>
                            ${j.motivo_resposta ? `<div style="font-size:0.73rem; color:#64748b; margin-top:2px;">Parecer: <em>${_escaparHtmlProg(j.motivo_resposta)}</em></div>` : ""}
                        </div>
                        ${badgeJ}
                    </div>
                `;
            }).join("");

            blocoSolicitacaoHeHtml = `
                <div style="background:${corBg}; border:1.5px solid ${corBorda}; border-radius:14px; padding:14px 16px;">
                    <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:6px;">
                        <span style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:${corTitulo};">
                            Solicitação de Hora Extra (${solHe.qtd_horas_extras} func.)
                        </span>
                        <span style="font-size:0.72rem; font-weight:900; color:${corTitulo};">${statusLbl}</span>
                    </div>
                    <div style="font-size:0.83rem; color:#1e293b; line-height:1.45;">
                        <strong>Aprovador destinatário:</strong> ${_escaparHtmlProg(solHe.aprovador_nome)}
                    </div>
                    ${itensDetalhadosHtml}
                    ${solHe.respondido_por ? `<div style="font-size:0.75rem; color:#475569; margin-top:6px;">Última resposta por <strong>${_escaparHtmlProg(solHe.respondido_por)}</strong> em ${_escaparHtmlProg(solHe.respondido_em)}</div>` : ""}
                </div>
            `;
        } else if (parsedObs.horaExtra || parsedObs.movimentacoes) {
            blocoSolicitacaoHeHtml = `
                <div style="background:#eff6ff; border:1px solid #bfdbfe; border-radius:14px; padding:14px 16px;">
                    <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#1e40af; margin-bottom:8px;">
                        Solicitações e Justificativas Registradas
                    </div>
                    ${parsedObs.horaExtra ? `<div style="font-size:0.84rem; color:#1e3a8a; margin-bottom:${parsedObs.movimentacoes ? "8px" : "0"}; line-height:1.45;"><strong>${_escaparHtmlProg(parsedObs.horaExtra)}</strong></div>` : ""}
                    ${parsedObs.movimentacoes ? `<div style="font-size:0.82rem; color:#1e40af; line-height:1.45;"><strong>Detalhe das Movimentações:</strong> ${_escaparHtmlProg(parsedObs.movimentacoes)}</div>` : ""}
                </div>
            `;
        }

        const textoObsLivre = parsedObs.obsLivre.length
            ? _escaparHtmlProg(parsedObs.obsLivre.join(" • "))
            : "Nenhuma observação adicional registrada pelo gestor.";

        const condutaGestorHtml = r.conduta_assistencial
            ? `<div style="padding: 13px 16px; border-radius: 14px; background: #eff6ff; border: 1.5px solid #93c5fd; font-size: 0.84rem; color: #1e3a8a; line-height: 1.5;">
                   <div style="font-size:0.72rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#1d4ed8; margin-bottom:4px;">
                       Conduta Aplicada
                   </div>
                   <div><strong>Ocorrência:</strong> ${_escaparHtmlProg((r.conduta_assistencial.ocorrencias_lista || []).join(" + "))}</div>
                   <div><strong>Conduta:</strong> ${_escaparHtmlProg(r.conduta_assistencial.resumo_completo)}</div>
                   <div style="font-size:0.74rem; color:#475569; margin-top:4px;">Registrado por ${_escaparHtmlProg(r.conduta_assistencial.registrado_por)} em ${_escaparHtmlProg(r.conduta_assistencial.atualizado_em)}</div>
               </div>`
            : "";

        document.getElementById("det-rel-conteudo").innerHTML = `
            <div style="display:flex; flex-direction:column; gap:16px;">
                <div style="background:#f0fdf4; border:1px solid #bbf7d0; border-radius:14px; padding:12px 16px;">
                    <span style="display:block; font-size:0.7rem; font-weight:800; text-transform:uppercase; color:#047857;">Enfermeiro(a) Responsável</span>
                    <strong style="display:block; font-size:0.9rem; color:#0f172a; margin-top:2px;">${_escaparHtmlProg(parsedObs.enfermeiro || "--")}</strong>
                </div>

                <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                    <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#334155; margin-bottom:10px;">
                        Dimensionamento da Equipe
                    </div>
                    <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:12px; padding:12px 14px; margin-bottom:10px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;">
                        <div>
                            <span style="font-size:0.74rem; font-weight:700; color:#64748b;">Total de Colaboradores Programados na Escala</span>
                            <strong style="display:block; font-size:1.5rem; font-weight:800; color:#0f172a;">${r.qtd_programados} colab.</strong>
                        </div>
                        <div style="display:flex; gap:8px; flex-wrap:wrap;">
                            <span style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:8px; padding:5px 10px; font-size:0.78rem; font-weight:700; color:#0f172a;">Plantão 12h: <strong>${r.qtd_aux_12h || 0}</strong></span>
                            <span style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:8px; padding:5px 10px; font-size:0.78rem; font-weight:700; color:#0f172a;">6h Manhã: <strong>${r.qtd_aux_6h_manha || 0}</strong></span>
                            <span style="background:#f1f5f9; border:1px solid #e2e8f0; border-radius:8px; padding:5px 10px; font-size:0.78rem; font-weight:700; color:#0f172a;">6h Tarde: <strong>${r.qtd_aux_6h_tarde || 0}</strong></span>
                        </div>
                    </div>

                    <div class="prog-equipe-cards" style="margin-top:0;">
                        <div class="prog-mini-stat" style="background:#ffffff;">
                            <span class="prog-mini-lbl">Empréstimo</span>
                            <strong class="prog-mini-val val-red">-${r.qtd_emprestados}</strong>
                        </div>
                        <div class="prog-mini-stat" style="background:#ffffff;">
                            <span class="prog-mini-lbl">Recebidos</span>
                            <strong class="prog-mini-val val-green">+${r.qtd_recebidos}</strong>
                        </div>
                        <div class="prog-mini-stat stat-highlight">
                            <span class="prog-mini-lbl">Quadro Colaboradores</span>
                            <strong class="prog-mini-val val-blue">${r.qtd_efetivos}</strong>
                        </div>
                        <div class="prog-mini-stat" style="background:#eff6ff; border-color:#bfdbfe;">
                            <span class="prog-mini-lbl" style="color:#1e40af;">Solicitação HE</span>
                            <strong class="prog-mini-val" style="color:#1d4ed8;">${qtdHoraExtraSalva}</strong>
                        </div>
                    </div>

                    ${novosHtml}
                </div>

                ${blocoSolicitacaoHeHtml}

                <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                    <div class="prog-lista-header">Movimentações de Equipe</div>
                    <div class="prog-rem-items">${remHtml}</div>
                </div>

                <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:14px; padding:14px 16px;">
                    <div style="font-size:0.74rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#334155; margin-bottom:10px;">
                        Ocupação de Leitos e Indicadores
                    </div>
                    <div class="prog-kpi-grid">
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Leitos disponíveis</span>
                            <strong class="prog-kpi-val">${r.leitos_fisicos}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Leitos bloqueados</span>
                            <strong class="prog-kpi-val">${r.leitos_bloqueados}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Leitos operacionais</span>
                            <strong class="prog-kpi-val">${r.leitos_operacionais}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Pacientes internados</span>
                            <strong class="prog-kpi-val">${r.pacientes_internados}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Leitos vagos</span>
                            <strong class="prog-kpi-val">${r.leitos_vagos}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Taxa de ocupação</span>
                            <strong class="prog-kpi-val">${formatarDecimalBR(r.taxa_ocupacao)}%</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Pacientes / colab.</span>
                            <strong class="prog-kpi-val">${formatarDecimalBR(r.pacientes_por_colaborador)}</strong>
                        </div>
                        <div class="prog-kpi-box" style="background:#ffffff;">
                            <span class="prog-kpi-lbl">Leitos / colab.</span>
                            <strong class="prog-kpi-val">${formatarDecimalBR(r.leitos_por_colaborador)}</strong>
                        </div>
                    </div>
                </div>

                <div style="padding: 13px 16px; border-radius: 14px; background: #fffbeb; border: 1px solid #fde68a; font-size: 0.84rem; color: #78350f; line-height: 1.5;">
                    <div style="font-size:0.72rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; color:#92400e; margin-bottom:4px;">
                        Observações do Gestor
                    </div>
                    <div>${textoObsLivre}</div>
                </div>

                ${condutaGestorHtml}
            </div>
        `;

        document.getElementById("btn-det-rel-editar").onclick = async () => {
            fecharModalDetalheRelatorioProg();
            await alternarVisaoProgramacao("GERAR");
            document.getElementById("prog-filtro-unidade").value = "";
            filtrarSelectUnidadesProg();
            document.getElementById("prog-select-unidade").value = r.nome_unidade;
            document.getElementById("prog-data").value = r.data_iso;
            selecionarTurnoProgramacao(turnoNorm);
            irParaStepProgramacao(1, true);
        };

        document.getElementById("modal-detalhe-relatorio-prog").style.display = "flex";
    }

    function fecharModalDetalheRelatorioProg() {
        document.getElementById("modal-detalhe-relatorio-prog").style.display = "none";
    }

    function iniciarPollingTempoRealBentoProg() {
        if (_timerRealtimeBentoProg) clearInterval(_timerRealtimeBentoProg);
        _timerRealtimeBentoProg = setInterval(() => {
            const abaProg = document.getElementById("aba-programacao");
            const viewConsultar = document.getElementById("view-prog-consultar");
            const modalDetalhe = document.getElementById("modal-detalhe-relatorio-prog");
            const abaAtiva = abaProg && abaProg.classList.contains("active");
            const consultaVisivel = viewConsultar && viewConsultar.style.display !== "none";
            const modalFechado = !modalDetalhe || modalDetalhe.style.display !== "flex";

            if (abaAtiva && consultaVisivel && modalFechado) {
                carregarBentoRelatoriosProg(true);
            }
        }, 10000);
    }

    document.addEventListener("DOMContentLoaded", () => {
        if (document.getElementById("prog-select-unidade")) {
            carregarContextoProgramacao(true);
        }
        iniciarPollingTempoRealBentoProg();
    });
</script>
```

### Arquivo: `app/views/html/solicitacoes_he.html`
```html
<section id="aba-solicitacoes-he" class="tab-content">
    <section class="premium-kpi-panel" style="border-top: 4px solid #1e3a8a;">
        <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; margin-bottom:10px;">
            <div class="premium-kpi-header" style="margin-bottom:0; color:#1e3a8a;">
                Solicitações de Hora Extra • Quantidade de Horas
            </div>
            <span class="sol-he-live-pill">
                <span class="sol-he-live-dot"></span>
                <span>Tempo real ativo</span>
            </span>
        </div>

        <div class="premium-kpi-rings">
            <div class="premium-kpi-ring-card ring-pendente">
                <span class="premium-kpi-num" id="sol-he-kpi-pend">0</span>
                <span class="premium-kpi-lbl">HE em Análise</span>
            </div>
            <div class="premium-kpi-ring-card ring-info">
                <span class="premium-kpi-num" id="sol-he-kpi-minhas">0</span>
                <span class="premium-kpi-lbl">Pendentes p/ Mim</span>
            </div>
            <div class="premium-kpi-ring-card ring-analisada">
                <span class="premium-kpi-num" id="sol-he-kpi-aprov">0</span>
                <span class="premium-kpi-lbl">HE Aprovadas</span>
            </div>
            <div class="premium-kpi-ring-card ring-neutro">
                <span class="premium-kpi-num" id="sol-he-kpi-rec">0</span>
                <span class="premium-kpi-lbl">HE Recusadas</span>
            </div>
        </div>
        <div class="premium-kpi-footer-pill">Controle Individual de Horas Extras • FUNFARME</div>
    </section>

    <div class="sol-he-toolbar">
        <div class="sol-he-title-wrap">
            <div class="sol-he-title-row">
                <h2 class="panel-title" style="margin-bottom:0;">Fila de Aprovação</h2>
            </div>
            <div class="sol-he-subtitle">
                Aprove ou recuse cada solicitação individualmente por turno e centro de custo
            </div>
        </div>

        <div class="sol-he-filters">
            <label class="sol-he-check-pill">
                <input type="checkbox" id="chk-sol-he-minhas" onchange="carregarSolicitacoesHoraExtraRoot()">
                <span>Direcionadas a mim</span>
            </label>

            <select id="sel-sol-he-status" class="select-control" style="width:175px;" onchange="carregarSolicitacoesHoraExtraRoot()">
                <option value="PENDENTE" selected>Em Análise</option>
                <option value="APROVADA">Aprovadas</option>
                <option value="RECUSADA">Recusadas</option>
                <option value="TODOS">Todas</option>
            </select>

            <button type="button" class="btn btn-outline btn-sm" onclick="carregarSolicitacoesHoraExtraRoot()">
                Atualizar
            </button>
        </div>
    </div>

    <div id="lista-solicitacoes-he-container" class="sol-he-grid">
        <div style="grid-column:1/-1; text-align:center; padding:32px; color:#64748b;">Carregando solicitações...</div>
    </div>
</section>

<div id="modal-responder-sol-he" class="modal-backdrop modal-top">
    <div class="modal-card" style="max-width:460px;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div>
                <h3 id="resp-sol-he-titulo">Responder Solicitação</h3>
                <div class="modal-info" id="resp-sol-he-subtitulo">--</div>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalResponderSolHE()">Fechar</button>
        </div>

        <form onsubmit="confirmarRespostaSolHE(event)" class="modal-body-scroll" style="display:flex; flex-direction:column; gap:14px;">
            <input type="hidden" id="resp-sol-he-id">
            <input type="hidden" id="resp-sol-he-decisao">
            <input type="hidden" id="resp-sol-he-item-numero">

            <div class="field-group" style="margin-bottom:0;">
                <label for="resp-sol-he-motivo">Parecer / Observação (opcional)</label>
                <textarea
                    id="resp-sol-he-motivo"
                    class="textarea-control"
                    style="min-height:80px;"
                    placeholder="Informe um parecer opcional para o gestor..."
                ></textarea>
            </div>

            <div class="modal-actions">
                <button type="button" class="btn btn-secondary" onclick="fecharModalResponderSolHE()">Cancelar</button>
                <button type="submit" id="btn-confirmar-resp-sol-he" class="btn btn-primary">Confirmar</button>
            </div>
        </form>
    </div>
</div>

<script>
    let _timerRealtimeSolHE = null;
    let _ultimoHashSolHE = "";

    function _escaparHtmlSolHE(texto) {
        return String(texto ?? "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    function _escaparAtributoJsSolHE(texto) {
        return String(texto ?? "")
            .replace(/\\/g, "\\\\")
            .replace(/'/g, "\\'")
            .replace(/"/g, "&quot;");
    }

    async function carregarSolicitacoesHoraExtraRoot(silencioso = false) {
        const container = document.getElementById("lista-solicitacoes-he-container");
        if (!container) return;

        const status = document.getElementById("sel-sol-he-status")?.value || "PENDENTE";
        const minhas = document.getElementById("chk-sol-he-minhas")?.checked ? "1" : "0";

        if (!silencioso) {
            container.innerHTML = '<div style="grid-column:1/-1; text-align:center; padding:32px; color:#64748b;">Carregando solicitações...</div>';
        }

        try {
            const res = await fetch(
                `/api/root/solicitacoes-hora-extra?status=${encodeURIComponent(status)}&minhas=${minhas}`,
                { cache: "no-store" }
            );
            if (!res.ok) {
                if (!silencioso) {
                    container.innerHTML = `<div style="grid-column:1/-1; text-align:center; padding:24px; color:#dc2626;">Erro HTTP ${res.status} ao carregar solicitações.</div>`;
                }
                return;
            }
            const d = await res.json();
            if (!d.sucesso) {
                if (!silencioso) {
                    container.innerHTML = `<div style="grid-column:1/-1; text-align:center; padding:24px; color:#dc2626;">${_escaparHtmlSolHE(d.mensagem)}</div>`;
                }
                return;
            }

            const r = d.resumo || {};
            const elPend = document.getElementById("sol-he-kpi-pend");
            const elMinhas = document.getElementById("sol-he-kpi-minhas");
            const elAprov = document.getElementById("sol-he-kpi-aprov");
            const elRec = document.getElementById("sol-he-kpi-rec");

            if (elPend) elPend.innerText = r.pendentes ?? 0;
            if (elMinhas) elMinhas.innerText = r.minhas_pendentes ?? 0;
            if (elAprov) elAprov.innerText = r.aprovadas ?? 0;
            if (elRec) elRec.innerText = r.recusadas ?? 0;

            if (typeof atualizarBadgeNavSolicitacoesHE === "function") {
                atualizarBadgeNavSolicitacoesHE(r.pendentes ?? 0);
            }

            const lista = d.solicitacoes || [];
            const novoHash = JSON.stringify({ status, minhas, lista });
            if (silencioso && novoHash === _ultimoHashSolHE) {
                return;
            }
            _ultimoHashSolHE = novoHash;

            if (!lista.length) {
                container.innerHTML = '<div style="grid-column:1/-1; text-align:center; padding:36px; color:#64748b; background:#ffffff; border:1px solid #e2e8f0; border-radius:16px;">Nenhuma solicitação de hora extra encontrada para este filtro.</div>';
                return;
            }

            container.innerHTML = lista.map(s => {
                const qtdPend = Number(s.qtd_pendentes_item || 0);
                const qtdAprov = Number(s.qtd_aprovadas_item || 0);
                const qtdRec = Number(s.qtd_recusadas_item || 0);

                let badgeSt = '<span class="status-pill pill-pendente">Em Análise</span>';
                if (qtdPend === 0 && qtdAprov > 0 && qtdRec > 0) {
                    badgeSt = `<span class="status-pill" style="background:#dbeafe; color:#1e40af; border:1px solid #93c5fd;">${qtdAprov} Aprov • ${qtdRec} Rec</span>`;
                } else if (qtdPend === 0 && qtdAprov > 0) {
                    badgeSt = '<span class="status-pill pill-analisada">Aprovada</span>';
                } else if (qtdPend === 0 && qtdRec > 0) {
                    badgeSt = '<span class="status-pill pill-expirado">Recusada</span>';
                } else if (qtdPend > 0 && (qtdAprov > 0 || qtdRec > 0)) {
                    badgeSt = `<span class="status-pill pill-pendente">${qtdAprov} Aprov • ${qtdPend} Análise</span>`;
                }

                const unidadeAttr = _escaparAtributoJsSolHE(s.nome_unidade);
                const unidadeHtml = _escaparHtmlSolHE(s.nome_unidade);
                const dataBrHtml = _escaparHtmlSolHE(s.data_br);
                const turnoHtml = _escaparHtmlSolHE(s.turno);
                const solicitanteHtml = `${_escaparHtmlSolHE(s.solicitante_cracha)} - ${_escaparHtmlSolHE(s.solicitante_nome)}`;
                const aprovadorHtml = _escaparHtmlSolHE(s.aprovador_nome);

                const justsHtml = (s.justificativas || []).map(j => {
                    const stItem = (j.status || "PENDENTE").toUpperCase();
                    const numItem = String(j.numero || "01").padStart(2, "0");
                    const numItemAttr = _escaparAtributoJsSolHE(numItem);
                    let controleItemHtml = "";

                    if (stItem === "PENDENTE") {
                        controleItemHtml = `
                            <div class="sol-he-item-actions">
                                <button type="button" class="sol-he-btn-mini aprovar" onclick="abrirModalResponderSolHE(${Number(s.id)}, 'APROVADA', '${unidadeAttr}', 1, '${numItemAttr}')">
                                    Aprovar
                                </button>
                                <button type="button" class="sol-he-btn-mini recusar" onclick="abrirModalResponderSolHE(${Number(s.id)}, 'RECUSADA', '${unidadeAttr}', 1, '${numItemAttr}')">
                                    Recusar
                                </button>
                            </div>
                        `;
                    } else if (stItem === "APROVADA") {
                        controleItemHtml = `<span class="status-pill pill-analisada">Aprovada</span>`;
                    } else {
                        controleItemHtml = `<span class="status-pill pill-expirado">Recusada</span>`;
                    }

                    const detalheResp = stItem !== "PENDENTE" && j.respondido_por
                        ? `<div class="sol-he-item-sub">Por ${_escaparHtmlSolHE(j.respondido_por)} em ${_escaparHtmlSolHE(j.respondido_em || "")}${j.motivo_resposta ? ` • "${_escaparHtmlSolHE(j.motivo_resposta)}"` : ""}</div>`
                        : "";

                    return `
                        <div class="sol-he-item-row st-${stItem}">
                            <div class="sol-he-item-info">
                                <div class="sol-he-item-title">Solicitação ${_escaparHtmlSolHE(numItem)} • ${_escaparHtmlSolHE(j.justificativa)}</div>
                                ${detalheResp}
                            </div>
                            ${controleItemHtml}
                        </div>
                    `;
                }).join("");

                const acoesLoteHtml = qtdPend > 1
                    ? `
                        <div class="sol-he-batch-bar">
                            <button type="button" class="sol-he-btn-mini aprovar" onclick="abrirModalResponderSolHE(${Number(s.id)}, 'APROVADA', '${unidadeAttr}', ${qtdPend}, '')">
                                Aprovar Todas (${qtdPend})
                            </button>
                            <button type="button" class="sol-he-btn-mini recusar" onclick="abrirModalResponderSolHE(${Number(s.id)}, 'RECUSADA', '${unidadeAttr}', ${qtdPend}, '')">
                                Recusar Todas (${qtdPend})
                            </button>
                        </div>
                    `
                    : "";

                return `
                    <article class="sol-he-card ${s.direcionada_a_mim ? "is-mine" : ""}">
                        <div class="sol-he-card-top">
                            <div>
                                <div class="sol-he-unit-name">${unidadeHtml}</div>
                                <div class="sol-he-meta-line">${dataBrHtml} • ${turnoHtml} • Solicitante: ${solicitanteHtml}</div>
                            </div>
                            <div class="sol-he-badges">
                                <span class="sol-he-qty-pill">${Number(s.qtd_horas_extras)} ${Number(s.qtd_horas_extras) === 1 ? "Hora Extra" : "Horas Extras"}</span>
                                ${badgeSt}
                            </div>
                        </div>

                        <div class="sol-he-dest-box">
                            <span><strong>Aprovador:</strong> ${aprovadorHtml}</span>
                            ${s.direcionada_a_mim ? '<span class="sol-he-mine-tag">Direcionada a você</span>' : ""}
                        </div>

                        <div class="sol-he-items-list">
                            ${justsHtml}
                        </div>

                        ${acoesLoteHtml}
                    </article>
                `;
            }).join("");
        } catch (err) {
            if (!silencioso) {
                container.innerHTML = '<div style="grid-column:1/-1; text-align:center; padding:24px; color:#dc2626;">Erro ao carregar solicitações.</div>';
            }
        }
    }

    function abrirModalResponderSolHE(solId, decisao, unidade, qtd, itemNumero = "") {
        document.getElementById("resp-sol-he-id").value = solId;
        document.getElementById("resp-sol-he-decisao").value = decisao;
        document.getElementById("resp-sol-he-item-numero").value = itemNumero || "";
        document.getElementById("resp-sol-he-motivo").value = "";

        const isAprov = decisao === "APROVADA";
        const alvoTitulo = itemNumero ? `Solicitação ${itemNumero}` : `${qtd} ${qtd === 1 ? "Hora Extra" : "Horas Extras"}`;
        document.getElementById("resp-sol-he-titulo").innerText = isAprov ? `Aprovar ${alvoTitulo}` : `Recusar ${alvoTitulo}`;
        document.getElementById("resp-sol-he-subtitulo").innerText = `${unidade} • ${alvoTitulo}`;

        const btn = document.getElementById("btn-confirmar-resp-sol-he");
        btn.className = isAprov ? "btn btn-success" : "btn btn-danger";
        btn.innerText = isAprov ? "Confirmar Aprovação" : "Confirmar Recusa";

        document.getElementById("modal-responder-sol-he").style.display = "flex";
    }

    function fecharModalResponderSolHE() {
        document.getElementById("modal-responder-sol-he").style.display = "none";
    }

    async function confirmarRespostaSolHE(e) {
        e.preventDefault();
        const solId = document.getElementById("resp-sol-he-id").value;
        const decisao = document.getElementById("resp-sol-he-decisao").value;
        const motivo = document.getElementById("resp-sol-he-motivo").value.trim();
        const itemNumero = document.getElementById("resp-sol-he-item-numero").value.trim();

        const btn = document.getElementById("btn-confirmar-resp-sol-he");
        btn.disabled = true;
        btn.innerText = "Salvando...";

        try {
            const res = await fetch(`/api/root/solicitacoes-hora-extra/${solId}/responder`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    decisao,
                    motivo,
                    item_numero: itemNumero !== "" ? itemNumero : null,
                }),
            });
            const d = await res.json();
            mostrarToast(d.mensagem, !d.sucesso);
            if (d.sucesso) {
                fecharModalResponderSolHE();
                _ultimoHashSolHE = "";
                await carregarSolicitacoesHoraExtraRoot();
            }
        } catch (err) {
            mostrarToast("Erro ao registrar decisão.", true);
        } finally {
            btn.disabled = false;
        }
    }

    function iniciarPollingTempoRealSolHE() {
        if (_timerRealtimeSolHE) clearInterval(_timerRealtimeSolHE);
        _timerRealtimeSolHE = setInterval(() => {
            const abaSol = document.getElementById("aba-solicitacoes-he");
            const modalResp = document.getElementById("modal-responder-sol-he");
            const modalAberto = modalResp && modalResp.style.display === "flex";

            if (abaSol && abaSol.classList.contains("active") && !modalAberto) {
                carregarSolicitacoesHoraExtraRoot(true);
            } else if (typeof carregarMetricasRoot === "function") {
                carregarMetricasRoot();
            }
        }, 10000);
    }

    document.addEventListener("DOMContentLoaded", () => {
        iniciarPollingTempoRealSolHE();
    });
</script>
```

### Arquivo: `app/views/html/visao_global.html`
```html
<style>
    @keyframes anShakeErro {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-4px); }
        75% { transform: translateX(4px); }
    }
    .campo-erro-destaque {
        border: 2px solid #dc2626 !important;
        background-color: #fef2f2 !important;
        border-radius: 12px;
        box-shadow: 0 0 0 3px rgba(220, 38, 38, 0.16) !important;
        animation: anShakeErro 0.25s ease;
    }
    .choice-cards-grid.campo-erro-destaque {
        padding: 6px;
    }
</style>

<section id="aba-faltas" class="tab-content active">
    <div class="panel">
        <div class="panel-header">
            <h2 class="panel-title" id="titulo-aba-faltas">{{ 'Visão Global por Gestor' if perfil == 'ROOT' else 'Análise de Faltas' }}</h2>
            <div class="filters-row">
                <button type="button" class="btn btn-primary" onclick="carregarFaltas()">Atualizar</button>
            </div>
        </div>

        {% if perfil != 'ROOT' %}
        <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap; background:#f8fafc; border:1px solid #e2e8f0; border-radius:12px; padding:9px 14px; margin-bottom:14px; font-size:0.8rem; color:#334155;">
            <strong style="color:var(--funfarme-blue);">Meus Centros de Custo:</strong>
            <span id="lbl-gestor-ccs-vinculados">Carregando...</span>
        </div>
        {% endif %}

        <div id="banner-gestor-selecionado" class="gestor-detalhe-banner">
            <div>
                <strong id="lbl-vg-gestor-nome" style="color:var(--funfarme-blue); font-size:0.95rem;">--</strong>
                <div id="lbl-vg-gestor-resumo" style="font-size:0.78rem; color:#334155; margin-top:2px;">--</div>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
                <button type="button" class="btn btn-outline btn-sm" onclick="abrirModalHistoricoGestor()">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
                    Histórico
                </button>
                <button type="button" class="btn btn-primary btn-sm" onclick="voltarListaGestoresGlobal()">← Voltar para Gestores</button>
            </div>
        </div>

        <div id="barra-ferramentas-ocorrencias" class="ocorrencias-toolbar {{ 'is-hidden' if perfil == 'ROOT' else '' }}">
            <div class="toolbar-group-filters">
                <input type="text" id="filtro-busca" class="input-control" placeholder="Buscar nome, crachá ou cargo..." oninput="filtrarTabelaFaltas()">
                <select id="filtro-status" class="select-control" onchange="aoMudarFiltroStatus()">
                    <option value="PENDENTE" selected>Pendentes</option>
                    <option value="ANALISADA">Analisadas</option>
                </select>
            </div>
            <div class="toolbar-group-actions">
                {% if perfil != 'ROOT' %}
                <button type="button" class="btn btn-outline" onclick="abrirModalHistoricoGestor()">
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
                    Histórico
                </button>
                {% endif %}
                <button type="button" id="btn-buscar-outro-setor" class="btn btn-outline" onclick="abrirModalPuxarColaborador()">Buscar de Outro Setor</button>
            </div>
        </div>

        <div id="grid-gestores-global" class="gestores-global-grid" style="display:none;"></div>

        <div id="grid-faltas-bento" class="bento-ocorrencias-grid">
            <div style="grid-column: 1 / -1; text-align:center; color:#64748b; padding: 24px;">Carregando ocorrências...</div>
        </div>
    </div>
</section>

<!-- MODAL HISTÓRICO DE MOVIMENTAÇÕES (ROOT E GESTOR) -->
<div id="modal-historico-gestor" class="modal-backdrop">
    <div class="modal-card modal-lg">
        <div class="modal-header">
            <div>
                <h3>Histórico de Movimentações</h3>
                <div class="modal-info" id="hist-gestor-subtitulo">--</div>
            </div>
            <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
                <input type="text" id="filtro-hist-gestor" class="input-control" style="padding:7px 11px; font-size:0.8rem;" placeholder="Filtrar colaborador, autor ou ação..." oninput="filtrarHistoricoGestor()">
                <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalHistoricoGestor()">Fechar</button>
            </div>
        </div>
        <div class="modal-body-scroll table-wrapper">
            <table>
                <thead>
                    <tr>
                        <th style="width: 135px;">Data / Hora</th>
                        <th style="width: 155px;">Movimentação</th>
                        <th>Colaborador</th>
                        <th style="width: 105px;">Data Falta</th>
                        <th>Setor</th>
                        <th>Executado por</th>
                        <th>Detalhe / Motivo</th>
                    </tr>
                </thead>
                <tbody id="tbody-historico-gestor">
                    <tr><td colspan="7" style="text-align:center; color:#64748b;">Carregando histórico...</td></tr>
                </tbody>
            </table>
        </div>
    </div>
</div>

<!-- MODAL DETALHES, MOVER CC, DEVOLVER CC & DESFAZER ANÁLISE -->
<div id="modal-detalhes-ocorrencia" class="modal-backdrop">
    <div class="modal-card" onclick="event.stopPropagation()">
        <div class="modal-header">
            <h3>Detalhes da Ocorrência</h3>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalDetalhesOcorrencia()">Fechar</button>
        </div>
        <div class="detalhe-hero">
            <div class="detalhe-hero-avatar" id="det-hero-avatar"></div>
            <div style="min-width: 0; flex: 1;">
                <div style="font-size: 1rem; font-weight: 800;" id="det-nome">--</div>
                <div style="font-size: 0.8rem; color: var(--text-muted); font-weight: 600; margin-top: 2px;" id="det-cargo">--</div>
            </div>
            <div id="det-status-badge"></div>
        </div>
        <div class="detalhe-grid">
            <div class="detalhe-item"><div class="detalhe-item-label">Crachá</div><div class="detalhe-item-val" id="det-cracha">--</div></div>
            <div class="detalhe-item"><div class="detalhe-item-label">Data da Ocorrência</div><div class="detalhe-item-val" id="det-data">--</div></div>
            <div class="detalhe-item" style="grid-column: 1 / -1;"><div class="detalhe-item-label">Centro de Custo Atual</div><div class="detalhe-item-val" id="det-cc">--</div></div>
        </div>

        <div id="det-movimentado-box" style="display:none; background:#eef2ff; border:1.5px solid #818cf8; border-radius:12px; padding:11px 14px; font-size:0.81rem; color:#312e81; font-weight:700; margin-bottom: 12px; align-items:center; justify-content:space-between; gap:10px; flex-wrap:wrap;">
            <span id="lbl-det-movimentado">--</span>
            <button type="button" class="btn btn-warning btn-sm" id="btn-devolver-cc" onclick="solicitarDevolucaoCC()">Devolver CC</button>
        </div>

        <div id="det-auditoria-box" style="display:none; background:#ecfdf5; border:1px solid #a7f3d0; border-radius:12px; padding:12px 14px; font-size:0.82rem; color:#065f46; line-height:1.45; margin-bottom: 12px;"></div>

        <div id="det-desfazer-box" class="desfazer-motivo-box">
            <label for="input-motivo-desfazer" style="display:block; font-size:0.82rem; font-weight:700; color:#b91c1c; margin-bottom:6px;">
                Qual o motivo de estar desfazendo esta análise? *
            </label>
            <textarea id="input-motivo-desfazer" class="textarea-control" style="min-height:70px; margin-bottom:10px;" placeholder="Ex: Lançamento incorreto, troca de informação do gestor..." oninput="limparErroAnalise(this)"></textarea>
            <div style="display:flex; justify-content:flex-end; gap:8px;">
                <button type="button" class="btn btn-secondary btn-sm" onclick="toggleDesfazerBox(false)">Cancelar</button>
                <button type="button" class="btn btn-danger btn-sm" id="btn-confirmar-desfazer" onclick="confirmarDesfazerAnalise()">Confirmar Desfazer</button>
            </div>
        </div>

        <div id="det-acoes-analisada-bar" class="modal-actions" style="display:none; justify-content:flex-end;">
            <button type="button" class="btn btn-danger" id="btn-abrir-desfazer" onclick="toggleDesfazerBox(true)">Desfazer</button>
        </div>

        <div id="det-mover-cc-box" class="mover-cc-box">
            <label style="display:block; font-size:0.82rem; font-weight:700; color:var(--funfarme-blue); margin-bottom:8px;">Enviar ocorrência para qual Centro de Custo?</label>
            <input type="text" id="input-busca-cc-destino" class="input-control" style="width: 100%; margin-bottom: 8px;" placeholder="Filtrar setor de destino..." oninput="filtrarSelectCCDestino()">
            <select id="select-cc-destino" class="select-control" style="width: 100%; margin-bottom: 10px;" onchange="limparErroAnalise(this)"></select>
            <div style="display:flex; justify-content:flex-end; gap:8px;">
                <button type="button" class="btn btn-secondary btn-sm" onclick="toggleMoverCCBox(false)">Cancelar</button>
                <button type="button" class="btn btn-primary btn-sm" id="btn-confirmar-mover-cc" onclick="confirmarMoverCentroCusto()">Confirmar Transferência</button>
            </div>
        </div>

        <div id="det-acoes-bar" class="modal-actions">
            <button type="button" class="btn btn-outline" id="btn-abrir-mover-cc" onclick="toggleMoverCCBox(true)">Mover Centro de Custo</button>
            <button type="button" class="btn btn-primary" id="btn-iniciar-analise-det">Analisar Falta</button>
        </div>
    </div>
</div>

<!-- MODAL BUSCAR EXTERNA -->
<div id="modal-puxar-colaborador" class="modal-backdrop">
    <div class="modal-card">
        <div class="modal-header">
            <div><h3>Buscar Colaborador de Outro Setor</h3><div class="modal-info">Traga uma ocorrência pendente de outro setor</div></div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalPuxarColaborador()">Fechar</button>
        </div>
        <div class="field-group" style="margin-bottom: 12px;">
            <label for="input-busca-externa">Pesquisar por Crachá ou Nome *</label>
            <input type="text" id="input-busca-externa" class="input-control" placeholder="Digite o crachá ou nome..." autocomplete="off" oninput="buscarOcorrenciasExternasDebounced()">
        </div>
        <div id="lista-ocorrencias-externas" class="modal-body-scroll" style="max-height: 260px; display: flex; flex-direction: column; gap: 8px;"></div>
        <div id="box-destino-puxar" class="mover-cc-box" style="margin-top: 14px;">
            <div style="font-size:0.83rem; margin-bottom: 8px;" id="lbl-resumo-puxar">--</div>
            <div class="field-group" style="margin-bottom: 10px;">
                <label for="select-meu-cc-destino">Alocar em qual Centro de Custo? *</label>
                <select id="select-meu-cc-destino" class="select-control"></select>
            </div>
            <div style="display:flex; justify-content:flex-end; gap:8px;">
                <button type="button" class="btn btn-secondary btn-sm" onclick="cancelarSelecaoPuxar()">Cancelar</button>
                <button type="button" class="btn btn-success btn-sm" id="btn-confirmar-puxar" onclick="confirmarPuxarColaborador()">Trazer para Meu Setor</button>
            </div>
        </div>
    </div>
</div>

<!-- MODAL ANÁLISE OPERACIONAL -->
<div id="modal-analise" class="modal-backdrop">
    <div class="modal-card" style="overflow-x: hidden;" onclick="event.stopPropagation()">
        <div class="modal-header">
            <div><h3>Análise Operacional</h3><div class="modal-info" id="modal-subtitulo">Colaborador • Data</div></div>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fecharModalAnalise()">Fechar</button>
        </div>
        <div class="progress-container">
            <div class="progress-header">
                <span class="progress-step-label" id="lbl-progresso-etapa">Etapa 1 de 4</span>
                <span class="progress-pct-badge" id="lbl-progresso-pct">25% concluído</span>
            </div>
            <div class="progress-track"><div class="progress-fill" id="barra-progresso-fill" style="width: 25%;"></div></div>
        </div>
        <form id="form-analise-falta" onsubmit="event.preventDefault(); return false;" class="modal-body-scroll" style="overflow-x: hidden; max-width: 100%; box-sizing: border-box;">
            <input type="hidden" id="analise-ocorrencia-id">
            <input type="hidden" id="analise-faltante-id">
            <input type="hidden" id="analise-faltante-cc-codigo">
            <input type="hidden" id="cobridor-colaborador-id">
            <input type="hidden" id="hidden-autorizador-he-nome">

            <!-- ETAPA 1 -->
            <div id="an-step-pane-1" class="step-pane active" style="max-width: 100%; overflow-x: hidden; box-sizing: border-box;">
                <div class="single-question-card" style="max-width: 100%; box-sizing: border-box;">
                    <div class="single-question-title">1. Ausência programada pelo supervisor?</div>
                    <div id="grid-q-programada" class="choice-cards-grid">
                        <label class="choice-card"><input type="radio" name="q_programada" value="1" onchange="limparErroAnalise('grid-q-programada'); atualizarAcaoStep1()"><span>Sim</span></label>
                        <label class="choice-card"><input type="radio" name="q_programada" value="0" onchange="limparErroAnalise('grid-q-programada'); atualizarAcaoStep1()"><span>Não</span></label>
                    </div>
                </div>
                <div class="modal-actions" style="justify-content: flex-end;">
                    <button type="button" class="btn btn-secondary" onclick="fecharModalAnalise()">Cancelar</button>
                    <button type="button" class="btn btn-primary" id="btn-analise-step1-next" onclick="avancarDoStep1()">Próximo</button>
                    <button type="button" class="btn btn-success" id="btn-step1-salvar" style="display:none;" onclick="salvarAnaliseCompleta()">Salvar e Finalizar</button>
                </div>
            </div>

            <!-- ETAPA 2 -->
            <div id="an-step-pane-2" class="step-pane" style="max-width: 100%; overflow-x: hidden; box-sizing: border-box;">
                <div class="single-question-card" style="max-width: 100%; box-sizing: border-box;">
                    <div class="single-question-title">2. A falta foi comunicada com 2h de antecedência?</div>
                    <div id="grid-q-comunicada" class="choice-cards-grid">
                        <label class="choice-card"><input type="radio" name="q_comunicada" value="1" onchange="limparErroAnalise('grid-q-comunicada')"><span>Sim</span></label>
                        <label class="choice-card"><input type="radio" name="q_comunicada" value="0" onchange="limparErroAnalise('grid-q-comunicada')"><span>Não</span></label>
                    </div>
                </div>
                <div class="modal-actions">
                    <button type="button" class="btn btn-secondary" onclick="irStepAnalise(1)">Voltar</button>
                    <button type="button" class="btn btn-primary" onclick="avancarDoStep2()">Próximo</button>
                </div>
            </div>

            <!-- ETAPA 3 -->
            <div id="an-step-pane-3" class="step-pane" style="max-width: 100%; overflow-x: hidden; box-sizing: border-box;">
                <div class="single-question-card" style="max-width: 100%; box-sizing: border-box;">
                    <div class="single-question-title">3. Foi autorizado horas extras para a cobertura?</div>
                    <div id="grid-q-aut-he" class="choice-cards-grid">
                        <label class="choice-card"><input type="radio" name="q_aut_he" value="1" onchange="limparErroAnalise('grid-q-aut-he'); atualizarSubpergunta3a()"><span>Sim</span></label>
                        <label class="choice-card"><input type="radio" name="q_aut_he" value="0" onchange="limparErroAnalise('grid-q-aut-he'); atualizarSubpergunta3a()"><span>Não</span></label>
                    </div>

                    <div id="bloco-pergunta-3a" class="sub-question-block" style="max-width: 100%; box-sizing: border-box;">
                        <div class="sub-question-title">3a. Quem autorizou?</div>
                        <div id="grid-q-tipo-autorizador" class="choice-cards-grid" style="margin-bottom: 12px;">
                            <label class="choice-card">
                                <input type="radio" name="q_tipo_autorizador" value="PLANTAO_ADM" onchange="limparErroAnalise('grid-q-tipo-autorizador'); aoMudarTipoAutorizador()">
                                <span>Plantão Administrativo</span>
                            </label>
                            <label class="choice-card">
                                <input type="radio" name="q_tipo_autorizador" value="COORDENACAO" onchange="limparErroAnalise('grid-q-tipo-autorizador'); aoMudarTipoAutorizador()">
                                <span>GER/COORD/SUP</span>
                            </label>
                        </div>

                        <div id="box-select-autorizador" class="field-group" style="display:none; margin-bottom: 16px; max-width: 100%; min-width: 0;">
                            <label id="lbl-select-autorizador" for="select-autorizador-he" style="font-size:0.82rem; font-weight:700; color:#334155;">Selecione o responsável *</label>
                            <select id="select-autorizador-he" class="select-control" style="width: 100%; max-width: 100%; min-width: 0; box-sizing: border-box; text-overflow: ellipsis;" onchange="limparErroAnalise(this); aoSelecionarAutorizador()">
                                <option value="">Selecione...</option>
                            </select>
                        </div>

                        <div id="bloco-pergunta-3b" style="display:none; padding-top: 14px; border-top: 1px dashed #cbd5e1; max-width: 100%; box-sizing: border-box;">
                            <div class="sub-question-title">3b. Conseguiu cobertura para esta ausência?</div>
                            <div id="grid-q-cons-he" class="choice-cards-grid">
                                <label class="choice-card"><input type="radio" name="q_cons_he" value="1" onchange="limparErroAnalise('grid-q-cons-he'); atualizarCampoCobridor3a()"><span>Sim</span></label>
                                <label class="choice-card"><input type="radio" name="q_cons_he" value="0" onchange="limparErroAnalise('grid-q-cons-he'); atualizarCampoCobridor3a()"><span>Não</span></label>
                            </div>

                            <div class="cobertura-box" id="box-origem-cobertura" style="max-width: 100%; box-sizing: border-box;">
                                <label class="cobertura-label" for="input-busca-cobridor">Informe o crachá ou nome de quem cobriu *</label>
                                <div class="autocomplete-wrap" style="max-width: 100%;">
                                    <input type="text" id="input-busca-cobridor" class="input-control" style="width: 100%; box-sizing: border-box;" placeholder="Digite o crachá ou nome..." autocomplete="off" oninput="limparErroAnalise(this); buscarCobridorDebounced()">
                                    <div id="lista-resultados-cobridor" class="autocomplete-results"></div>
                                </div>
                                <div id="card-cobridor-selecionado" class="cobridor-selecionado-card">
                                    <div class="cobridor-selecionado-info"><strong id="lbl-cobridor-nome">--</strong><span id="lbl-cobridor-cc">--</span></div>
                                    <button type="button" class="btn btn-secondary btn-sm" onclick="limparCobridorSelecionado()">Trocar</button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="modal-actions">
                    <button type="button" class="btn btn-secondary" onclick="irStepAnalise(2)">Voltar</button>
                    <button type="button" class="btn btn-primary" id="btn-step3-next" onclick="avancarDoStep3()">Próximo</button>
                    <button type="button" class="btn btn-success" id="btn-step3-salvar" style="display:none;" onclick="salvarAnaliseCompleta()">Salvar e Finalizar</button>
                </div>
            </div>

            <!-- ETAPA 4: REDIMENSIONAMENTO INTERNO OU REMANEJAMENTO ENTRE SETORES -->
            <div id="an-step-pane-4" class="step-pane" style="max-width: 100%; overflow-x: hidden; box-sizing: border-box;">
                <div class="single-question-card" style="max-width: 100%; overflow: hidden; box-sizing: border-box;">
                    <div class="single-question-title">4. Adequação da equipe na ausência</div>
                    <div id="grid-q-tipo-adequacao" class="choice-cards-grid">
                        <label class="choice-card" style="min-width: 0;">
                            <input type="radio" name="q_tipo_adequacao" value="INTERNO" onchange="limparErroAnalise('grid-q-tipo-adequacao'); atualizarDetalhesStep4()">
                            <span>Redimensionamento interno</span>
                        </label>
                        <label class="choice-card" style="min-width: 0;">
                            <input type="radio" name="q_tipo_adequacao" value="REMANEJAMENTO" onchange="limparErroAnalise('grid-q-tipo-adequacao'); atualizarDetalhesStep4()">
                            <span>Remanejamento entre setores</span>
                        </label>
                    </div>

                    <!-- OPÇÃO A: REDIMENSIONAMENTO INTERNO -->
                    <div id="box-adequacao-interno" class="redivisao-detalhes-box" style="max-width: 100%; box-sizing: border-box;">
                        <div class="redivisao-grid">
                            <div class="field-group" style="min-width: 0;">
                                <label for="input-qtd-pacientes">Número de Pacientes *</label>
                                <input type="number" id="input-qtd-pacientes" class="input-control" style="width: 100%; box-sizing: border-box;" min="1" step="1" placeholder="Ex: 18" oninput="limparErroAnalise(this)">
                            </div>
                            <div class="field-group" style="min-width: 0;">
                                <label for="input-qtd-colaboradores">Número de Colaboradores *</label>
                                <input type="number" id="input-qtd-colaboradores" class="input-control" style="width: 100%; box-sizing: border-box;" min="1" step="1" placeholder="Ex: 4" oninput="limparErroAnalise(this)">
                            </div>
                        </div>
                    </div>

                    <!-- OPÇÃO B: REMANEJAMENTO ENTRE SETORES -->
                    <div id="box-adequacao-remanejamento" class="redivisao-detalhes-box" style="max-width: 100%; overflow: hidden; box-sizing: border-box;">
                        <div style="display: grid; grid-template-columns: 105px minmax(0, 1fr); gap: 10px; align-items: end; margin-bottom: 10px;">
                            <div class="field-group" style="margin-bottom: 0; min-width: 0;">
                                <label for="input-qtd-colab-remanejado">Qtd. Colab. *</label>
                                <input type="number" id="input-qtd-colab-remanejado" class="input-control" style="width: 100%; box-sizing: border-box;" min="1" step="1" value="1" placeholder="1" oninput="limparErroAnalise(this)">
                            </div>

                            <div class="field-group" style="margin-bottom: 0; min-width: 0;">
                                <label for="input-filtro-cc-remanejamento">Filtrar Centro de Custo</label>
                                <input type="text" id="input-filtro-cc-remanejamento" class="input-control" style="width: 100%; box-sizing: border-box;" placeholder="Código ou nome..." oninput="filtrarSelectCCRemanejamento()">
                            </div>
                        </div>

                        <div class="field-group" style="margin-bottom: 10px; min-width: 0; max-width: 100%;">
                            <label for="select-cc-origem-remanejamento">Centro de Custo de origem (de quem veio) *</label>
                            <select id="select-cc-origem-remanejamento" class="select-control" style="width: 100%; max-width: 100%; min-width: 0; box-sizing: border-box; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;" onchange="limparErroAnalise(this)"></select>
                        </div>

                        <button type="button" class="btn btn-outline btn-sm" style="width: 100%; justify-content: center; margin-bottom: 12px;" onclick="adicionarCCRemanejamentoFalta()">
                            + Adicionar Centro de Custo
                        </button>

                        <div id="wrap-lista-ccs-remanejados" style="display: none; border-top: 1px dashed #cbd5e1; padding-top: 10px; max-width: 100%;">
                            <div style="display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 8px; flex-wrap: wrap;">
                                <span style="font-size: 0.78rem; font-weight: 700; color: #475569;">Centros de Custo adicionados:</span>
                                <span id="lbl-total-colab-remanejados" class="status-pill pill-analisada" style="font-size: 0.72rem;">Total: 0 colab.</span>
                            </div>
                            <div id="lista-ccs-remanejados" style="display: flex; flex-direction: column; gap: 6px; max-width: 100%;"></div>
                        </div>
                    </div>
                </div>
                <div class="modal-actions">
                    <button type="button" class="btn btn-secondary" onclick="irStepAnalise(3)">Voltar</button>
                    <button type="button" class="btn btn-success" id="btn-step4-salvar" onclick="salvarAnaliseCompleta()">Salvar e Finalizar</button>
                </div>
            </div>
        </form>
    </div>
</div>

<script>
    let LISTA_PLANTAO_ADM = [
        "Ana Paula Augusto Valverde",
        "Débora Augusto Valverde",
        "Janaina Souza de Lima",
        "Kátia Luciana Franca Pereira",
        "Rafaela Marqui",
        "Suzilene Ribeiro",
        "Juliane Cristina Souza Ferraroni"
    ];

    let LISTA_COORDENACAO = [
        "Rafaela Marqui",
        "Ana Paula Valverde",
        "Bruna Barozzi",
        "Débora Valverde",
        "Paula Vasconcelos",
        "Angelica Botozzo",
        "Daniele Pontão",
        "Gedalia Pettinelli",
        "Samantha Melara",
        "Cleber Candido"
    ];

    async function carregarListasAutorizacaoFaltas() {
        try {
            const res = await fetch("/api/listas-autorizacao", { cache: "no-store" });
            if (!res.ok) return;
            const d = await res.json();
            if (d.sucesso) {
                if (Array.isArray(d.PLANTAO_ADM) && d.PLANTAO_ADM.length) {
                    LISTA_PLANTAO_ADM = d.PLANTAO_ADM;
                }
                if (Array.isArray(d.COORDENACAO) && d.COORDENACAO.length) {
                    LISTA_COORDENACAO = d.COORDENACAO;
                }
            }
        } catch (err) {
            console.error("Erro ao carregar listas de autorização:", err);
        }
    }

    let listaFaltasCache = [];
    let listaGestoresGlobal = [], gestorSelecionadoGlobal = null;
    let usuarioProprioId = null;
    let listaHistoricoGestorCache = [];
    let cobridorSelecionadoObj = null;
    let autorizadorHeSelecionadoAtual = "";
    let listaCCsRemanejadosFalta = [];
    let ocorrenciaDetalheAtual = null, ocorrenciaExternaSelecionada = null;
    let timerBuscaCobridor = null, timerBuscaExterna = null;
    let dataOcorrenciaAtual = "", faltanteCrachaAtual = "";
    let _abortControllerFaltas = null;

    function marcarErroAnalise(elOrId) {
        const el = typeof elOrId === "string" ? document.getElementById(elOrId) : elOrId;
        if (!el) return;
        el.classList.remove("campo-erro-destaque");
        void el.offsetWidth;
        el.classList.add("campo-erro-destaque");
        if (typeof el.focus === "function") el.focus();
    }

    function limparErroAnalise(elOrId) {
        const el = typeof elOrId === "string" ? document.getElementById(elOrId) : elOrId;
        if (el) el.classList.remove("campo-erro-destaque");
    }

    function limparTodosErrosAnalise() {
        document.querySelectorAll(".campo-erro-destaque").forEach(el => el.classList.remove("campo-erro-destaque"));
    }

    function atualizarVisibilidadeFiltrosRoot(exibir) {
        if (PERFIL_LOGADO !== "ROOT") return;
        const barra = document.getElementById("barra-ferramentas-ocorrencias");
        if (barra) barra.classList.toggle("is-hidden", !exibir);
    }

    function aoMudarFiltroStatus() {
        if (PERFIL_LOGADO === "ROOT" && gestorSelecionadoGlobal) {
            aplicarFiltroNoGestorSelecionado();
            return;
        }
        carregarFaltas();
    }

    function voltarListaGestoresGlobal() {
        gestorSelecionadoGlobal = null;
        atualizarVisibilidadeFiltrosRoot(false);
        document.getElementById("banner-gestor-selecionado").style.display = "none";
        document.getElementById("grid-faltas-bento").style.display = "none";
        document.getElementById("grid-gestores-global").style.display = "grid";
        renderizarGestoresVisaoGlobal(listaGestoresGlobal);
    }

    function selecionarGestorVisaoGlobal(gestorId) {
        const g = listaGestoresGlobal.find(item => item.id === gestorId);
        if (!g) return;
        gestorSelecionadoGlobal = g;

        atualizarVisibilidadeFiltrosRoot(true);
        document.getElementById("grid-gestores-global").style.display = "none";
        document.getElementById("banner-gestor-selecionado").style.display = "flex";
        document.getElementById("lbl-vg-gestor-nome").innerText = `${g.nome} (Crachá ${g.cracha})`;
        const ccsTexto = (g.centros_custo || []).join(" • ") || "Sem CC vinculado";
        document.getElementById("lbl-vg-gestor-resumo").innerText =
            `Análises feitas: ${g.analises_feitas} • Pendentes: ${g.pendentes} | Setores: ${ccsTexto}`;

        document.getElementById("grid-faltas-bento").style.display = "grid";
        aplicarFiltroNoGestorSelecionado();
    }

    function aplicarFiltroNoGestorSelecionado() {
        if (!gestorSelecionadoGlobal) return;
        const status = document.getElementById("filtro-status").value;
        const termo = (document.getElementById("filtro-busca").value || "").toLowerCase().trim();

        let itens = (gestorSelecionadoGlobal.ocorrencias || []).filter(o => o.status === status);
        if (termo) {
            itens = itens.filter(f =>
                f.colaborador_nome.toLowerCase().includes(termo) ||
                f.cracha.toLowerCase().includes(termo) ||
                f.data_ocorrencia.toLowerCase().includes(termo) ||
                (f.cargo || "").toLowerCase().includes(termo) ||
                f.centro_custo.toLowerCase().includes(termo)
            );
        }
        listaFaltasCache = itens;
        renderizarBentoFaltas(itens);
    }

    function renderizarGestoresVisaoGlobal(lista) {
        const grid = document.getElementById("grid-gestores-global");
        if (!lista.length) {
            grid.innerHTML = '<div style="grid-column:1/-1;text-align:center;color:#64748b;padding:24px;">Nenhum gestor encontrado.</div>';
            return;
        }

        grid.innerHTML = lista.map(g => {
            const ccsLista = g.centros_custo || [];
            const ccsHtml = ccsLista.length
                ? `<div style="margin-top:6px; display:flex; flex-wrap:wrap; gap:4px;">
                       ${ccsLista.map(cc => `<span style="font-size:0.68rem; font-weight:700; padding:2px 8px; border-radius:999px; background:#eff6ff; color:#1e40af; border:1px solid #bfdbfe;">${cc}</span>`).join("")}
                   </div>`
                : '<div style="font-size:0.72rem; color:#94a3b8; margin-top:4px;">Sem CC vinculado</div>';

            return `
                <div class="gestor-global-card" onclick="selecionarGestorVisaoGlobal(${g.id})" title="Clique para ver análises e pendências deste gestor">
                    <div>
                        <div class="gestor-global-nome">${g.nome}</div>
                        <div class="gestor-global-sub">Crachá: ${g.cracha}</div>
                        ${ccsHtml}
                    </div>
                    <div class="gestor-global-stats">
                        <div class="gestor-stat-box gestor-stat-feitas">
                            <span class="gestor-stat-num">${g.analises_feitas}</span>
                            <span class="gestor-stat-lbl">Análises Feitas</span>
                        </div>
                        <div class="gestor-stat-box gestor-stat-pend">
                            <span class="gestor-stat-num">${g.pendentes}</span>
                            <span class="gestor-stat-lbl">Pendentes</span>
                        </div>
                    </div>
                </div>
            `;
        }).join("");
    }

    async function carregarFaltas() {
        if (_abortControllerFaltas) {
            _abortControllerFaltas.abort();
        }
        _abortControllerFaltas = new AbortController();
        const signal = _abortControllerFaltas.signal;

        carregarListasAutorizacaoFaltas();

        if (PERFIL_LOGADO === "ROOT") {
            const gridGestores = document.getElementById("grid-gestores-global");
            const gridBento = document.getElementById("grid-faltas-bento");
            gridGestores.innerHTML = '<div style="grid-column:1/-1;text-align:center;color:#64748b;padding:24px;">Carregando gestores...</div>';
            try {
                const res = await fetch("/api/visao-global/gestores", { signal, cache: "no-store" });
                const data = await res.json();
                if (!data.sucesso) {
                    gridGestores.innerHTML = `<div style="grid-column:1/-1;text-align:center;color:#dc2626;">${data.mensagem}</div>`;
                    return;
                }
                listaGestoresGlobal = data.gestores || [];
                if (gestorSelecionadoGlobal) {
                    const atualizado = listaGestoresGlobal.find(x => x.id === gestorSelecionadoGlobal.id);
                    if (atualizado) {
                        selecionarGestorVisaoGlobal(atualizado.id);
                        return;
                    }
                    gestorSelecionadoGlobal = null;
                }
                atualizarVisibilidadeFiltrosRoot(false);
                document.getElementById("banner-gestor-selecionado").style.display = "none";
                gridBento.style.display = "none";
                gridGestores.style.display = "grid";
                renderizarGestoresVisaoGlobal(listaGestoresGlobal);
            } catch (err) {
                if (err.name !== "AbortError") {
                    gridGestores.innerHTML = '<div style="grid-column:1/-1;text-align:center;color:#dc2626;">Erro ao carregar gestores.</div>';
                }
            }
            return;
        }

        const selectStatus = document.getElementById("filtro-status");
        const status = (selectStatus ? selectStatus.value : "PENDENTE").toUpperCase();
        const grid = document.getElementById("grid-faltas-bento");
        grid.style.display = "grid";
        grid.innerHTML = `<div style="grid-column:1/-1;text-align:center;color:#64748b;padding:28px;">Carregando ocorrências (${status === "ANALISADA" ? "Analisadas" : "Pendentes"})...</div>`;

        try {
            const res = await fetch(`/api/faltas?status=${encodeURIComponent(status)}`, { signal, cache: "no-store" });
            const data = await res.json();
            if (!data.sucesso) {
                grid.innerHTML = `<div style="grid-column:1/-1;text-align:center;color:#dc2626;">${data.mensagem}</div>`;
                return;
            }
            listaFaltasCache = data.faltas || [];
            usuarioProprioId = data.usuario_id || usuarioProprioId;
            if (data.kpis_gestor) {
                document.getElementById("kpi-pendentes").innerText = data.kpis_gestor.pendentes;
                document.getElementById("kpi-analisadas").innerText = data.kpis_gestor.analisadas;
            }
            filtrarTabelaFaltas();
        } catch (err) {
            if (err.name !== "AbortError") {
                grid.innerHTML = '<div style="grid-column:1/-1;text-align:center;color:#dc2626;">Falha ao carregar ocorrências.</div>';
            }
        }
    }

    function filtrarTabelaFaltas() {
        if (PERFIL_LOGADO === "ROOT") {
            if (gestorSelecionadoGlobal) aplicarFiltroNoGestorSelecionado();
            return;
        }
        const t = document.getElementById("filtro-busca").value.toLowerCase().trim();
        renderizarBentoFaltas(t ? listaFaltasCache.filter(f => f.colaborador_nome.toLowerCase().includes(t) || f.cracha.toLowerCase().includes(t) || f.data_ocorrencia.toLowerCase().includes(t) || (f.cargo || "").toLowerCase().includes(t) || f.centro_custo.toLowerCase().includes(t)) : listaFaltasCache);
    }

    // =========================================================================
    // MODAL HISTÓRICO DE MOVIMENTAÇÕES (ROOT E GESTOR)
    // =========================================================================
    async function abrirModalHistoricoGestor() {
        const targetId = PERFIL_LOGADO === "ROOT" ? gestorSelecionadoGlobal?.id : usuarioProprioId;
        if (!targetId) {
            mostrarToast("Não foi possível identificar o perfil para carregar o histórico.", true);
            return;
        }

        const modal = document.getElementById("modal-historico-gestor");
        const tbody = document.getElementById("tbody-historico-gestor");
        const inp = document.getElementById("filtro-hist-gestor");
        if (inp) inp.value = "";
        document.getElementById("hist-gestor-subtitulo").innerText =
            PERFIL_LOGADO === "ROOT" && gestorSelecionadoGlobal
                ? `${gestorSelecionadoGlobal.nome} (Crachá ${gestorSelecionadoGlobal.cracha})`
                : "Todas as movimentações dos meus Centros de Custo";
        tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; color:#64748b;">Carregando movimentações...</td></tr>';
        modal.style.display = "flex";

        try {
            const res = await fetch(`/api/visao-global/gestores/${targetId}/historico`);
            const data = await res.json();
            if (!data.sucesso) {
                tbody.innerHTML = `<tr><td colspan="7" style="text-align:center; color:#dc2626;">${data.mensagem}</td></tr>`;
                return;
            }
            listaHistoricoGestorCache = data.movimentacoes || [];
            renderizarHistoricoGestor(listaHistoricoGestorCache);
        } catch (e) {
            tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; color:#dc2626;">Erro ao carregar histórico.</td></tr>';
        }
    }

    function fecharModalHistoricoGestor() {
        const modal = document.getElementById("modal-historico-gestor");
        if (modal) modal.style.display = "none";
    }

    function filtrarHistoricoGestor() {
        const t = (document.getElementById("filtro-hist-gestor")?.value || "").toLowerCase().trim();
        renderizarHistoricoGestor(
            t ? listaHistoricoGestorCache.filter(m =>
                m.colaborador.toLowerCase().includes(t) ||
                m.setor.toLowerCase().includes(t) ||
                m.tipo_label.toLowerCase().includes(t) ||
                m.detalhe.toLowerCase().includes(t) ||
                (m.executado_por || "").toLowerCase().includes(t) ||
                m.data_falta.toLowerCase().includes(t)
            ) : listaHistoricoGestorCache
        );
    }

    function renderizarHistoricoGestor(lista) {
        const tbody = document.getElementById("tbody-historico-gestor");
        if (!tbody) return;
        if (!lista.length) {
            tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; color:#64748b;">Nenhuma movimentação registrada.</td></tr>';
            return;
        }
        tbody.innerHTML = lista.map(m => {
            const pillClass = m.tipo === "ANALISE"
                ? "pill-analisada"
                : (m.tipo === "TRANSFERENCIA" ? "pill-utilizado" : (m.tipo === "DEVOLUCAO" ? "pill-pendente" : "pill-expirado"));

            const autorHtml = m.outro_perfil
                ? `<div><strong>${m.executado_por}</strong></div><span class="status-pill pill-pendente" style="margin-top:3px; font-size:0.65rem;">Feito por outro perfil</span>`
                : `<span>${m.executado_por || "--"}</span>`;

            return `
                <tr ${m.outro_perfil ? 'style="background:#fffbeb;"' : ''}>
                    <td>${m.data_hora}</td>
                    <td><span class="status-pill ${pillClass}">${m.tipo_label}</span></td>
                    <td><strong>${m.colaborador}</strong></td>
                    <td>${m.data_falta}</td>
                    <td>${m.setor}</td>
                    <td>${autorHtml}</td>
                    <td>${m.detalhe}</td>
                </tr>
            `;
        }).join("");
    }

    function solicitarDevolucaoCC() {
        if (!ocorrenciaDetalheAtual) return;
        const destinoTxt = ocorrenciaDetalheAtual.cc_origem_nome || "setor de origem";
        abrirModalConfirmacao({
            titulo: "Devolver Centro de Custo",
            mensagem: `Deseja devolver <strong>${ocorrenciaDetalheAtual.colaborador_nome}</strong> para <strong>${destinoTxt}</strong>? Todas as ocorrências e análises vinculadas a este colaborador serão desfeitas e voltarão para Pendente.`,
            textoBotao: "Sim, Devolver CC",
            onConfirm: async () => {
                const res = await fetch(`/api/faltas/${ocorrenciaDetalheAtual.id}/devolver-cc`, {
                    method: "POST",
                    headers: { "Content-Type": "application/json" }
                });
                const d = await res.json();
                mostrarToast(d.mensagem, !d.sucesso);
                if (d.sucesso) {
                    fecharModalDetalhesOcorrencia();
                    await carregarFaltas();
                    await carregarMetricasRoot();
                }
            }
        });
    }

    function toggleDesfazerBox(exibir) {
        const box = document.getElementById("det-desfazer-box");
        if (!exibir) {
            box.style.display = "none";
            document.getElementById("input-motivo-desfazer").value = "";
            return;
        }
        box.style.display = "block";
        document.getElementById("input-motivo-desfazer").focus();
    }

    async function confirmarDesfazerAnalise() {
        if (!ocorrenciaDetalheAtual) return;
        const inpMotivo = document.getElementById("input-motivo-desfazer");
        const motivo = inpMotivo.value.trim();
        if (!motivo) {
            marcarErroAnalise(inpMotivo);
            mostrarToast("Informe o motivo para desfazer a análise.", true);
            return;
        }

        const btn = document.getElementById("btn-confirmar-desfazer");
        btn.disabled = true;
        btn.innerText = "Desfazendo...";

        try {
            const res = await fetch(`/api/faltas/${ocorrenciaDetalheAtual.id}/desfazer-analise`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ motivo })
            });
            const data = await res.json();
            mostrarToast(data.mensagem, !data.sucesso);
            if (data.sucesso) {
                fecharModalDetalhesOcorrencia();
                await carregarFaltas();
                await carregarMetricasRoot();
            }
        } catch (err) {
            mostrarToast("Erro ao desfazer análise.", true);
        } finally {
            btn.disabled = false;
            btn.innerText = "Confirmar Desfazer";
        }
    }

    function obterClasseSexo(sexo) {
        const s = (sexo || "").trim().toUpperCase();
        if (s === "M" || s === "MASCULINO") return "avatar-masculino";
        if (s === "F" || s === "FEMININO") return "avatar-feminino";
        return "avatar-neutro";
    }

    function renderSvgBonequinho(sexo, size = 34) {
        const s = (sexo || "").trim().toUpperCase();
        if (s === "F" || s === "FEMININO") {
            return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.35" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="5.8" r="3.3" fill="currentColor" fill-opacity="0.18"></circle><path d="M9.6 10.5h4.8l2.2 6.3H7.4l2.2-6.3z" fill="currentColor" fill-opacity="0.14"></path><line x1="10.2" y1="16.8" x2="10.2" y2="21"></line><line x1="13.8" y1="16.8" x2="13.8" y2="21"></line></svg>`;
        }
        return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.35" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="5.8" r="3.3" fill="currentColor" fill-opacity="0.18"></circle><path d="M7.5 15.5v-2.2a3.2 3.2 0 0 1 3.2-3.2h2.6a3.2 3.2 0 0 1 3.2 3.2v2.2h-9z" fill="currentColor" fill-opacity="0.14"></path><line x1="10.2" y1="15.5" x2="10.2" y2="21"></line><line x1="13.8" y1="15.5" x2="13.8" y2="21"></line></svg>`;
    }

    function renderIconesLinhaTempo(item) {
        const i1 = item.status === "ANALISADA"
            ? `<span class="tl-icon-badge tl-icon-3" title="Analisada"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg></span>`
            : `<span class="tl-icon-badge tl-icon-2" title="Pendente"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg></span>`;
        const i2 = `<span class="tl-icon-badge tl-icon-1" title="Data: ${item.data_ocorrencia}"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><rect x="3" y="4" width="18" height="18" rx="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></svg></span>`;
        const i3 = `<span class="tl-icon-badge tl-icon-1" title="Setor: ${item.codigo_cc} - ${item.centro_custo}"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path></svg></span>`;
        return `${i1}${i2}${i3}`;
    }

    function agruparFaltasPorColaborador(lista) {
        const mapa = new Map();
        for (const f of lista) {
            const k = f.colaborador_id || f.cracha;
            if (!mapa.has(k)) {
                mapa.set(k, {
                    colaborador_id: f.colaborador_id,
                    cracha: f.cracha,
                    colaborador_nome: f.colaborador_nome,
                    sexo: f.sexo,
                    cargo: f.cargo,
                    status: f.status,
                    movimentado_cc: Boolean(f.movimentado_cc),
                    movimentado_detalhe: f.movimentado_detalhe || "",
                    ocorrencias: []
                });
            }
            if (f.movimentado_cc) {
                mapa.get(k).movimentado_cc = true;
                mapa.get(k).movimentado_detalhe = f.movimentado_detalhe || mapa.get(k).movimentado_detalhe;
            }
            mapa.get(k).ocorrencias.push(f);
        }
        return Array.from(mapa.values());
    }

    function renderizarBentoFaltas(lista) {
        const grid = document.getElementById("grid-faltas-bento");
        grid.style.display = "grid";
        if (!lista.length) { grid.innerHTML = '<div style="grid-column:1/-1;text-align:center;color:#64748b;padding:28px;">Nenhuma ocorrência encontrada.</div>'; return; }
        grid.innerHTML = agruparFaltasPorColaborador(lista).map(g => {
            const isPend = g.status === "PENDENTE";
            const badgeMov = g.movimentado_cc
                ? `<span class="bento-movimentado-badge" title="${g.movimentado_detalhe || 'Colaborador movimentado de outro Centro de Custo'}">
                       <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><polyline points="17 1 21 5 17 9"></polyline><path d="M3 11V9a4 4 0 0 1 4-4h14"></path><polyline points="7 23 3 19 7 15"></polyline><path d="M21 13v2a4 4 0 0 1-4 4H3"></path></svg>
                       Movimentado de Outro CC
                   </span>`
                : "";
            const entries = g.ocorrencias.map(oc => `<div class="timeline-entry" onclick="event.stopPropagation(); abrirModalDetalhesOcorrencia(${oc.id})"><span class="timeline-date">${oc.data_ocorrencia}</span><span class="timeline-icons">${renderIconesLinhaTempo(oc)}</span></div>`).join("");
            return `<div class="bento-person-card ${g.movimentado_cc ? "card-movimentado" : ""}" onclick="abrirModalDetalhesOcorrencia(${g.ocorrencias[0].id})">
                ${badgeMov}
                <span class="bento-status-dot ${isPend ? "dot-pendente" : "dot-analisada"}"></span>
                <div class="bento-avatar-circle ${obterClasseSexo(g.sexo)} ${!isPend ? "avatar-analisada" : ""}">${renderSvgBonequinho(g.sexo, 34)}</div>
                <div class="bento-person-name">${g.colaborador_nome}</div>
                <div class="bento-person-role">${g.cargo || "Cargo não informado"}</div>
                <div class="bento-timeline">${entries}</div>
            </div>`;
        }).join("");
    }

    function abrirModalDetalhesOcorrencia(id) {
        const falta = listaFaltasCache.find(i => i.id === id); if (!falta) return;
        ocorrenciaDetalheAtual = falta;
        const av = document.getElementById("det-hero-avatar");
        av.className = `detalhe-hero-avatar ${obterClasseSexo(falta.sexo)}`;
        av.innerHTML = renderSvgBonequinho(falta.sexo, 28);
        document.getElementById("det-nome").innerText = falta.colaborador_nome;
        document.getElementById("det-cargo").innerText = falta.cargo || "---";
        document.getElementById("det-cracha").innerText = falta.cracha;
        document.getElementById("det-data").innerText = falta.data_ocorrencia;
        document.getElementById("det-cc").innerText = `${falta.codigo_cc} - ${falta.centro_custo}`;
        const isPend = falta.status === "PENDENTE";
        document.getElementById("det-status-badge").innerHTML = isPend ? '<span class="status-pill pill-pendente">PENDENTE</span>' : '<span class="status-pill pill-analisada">ANALISADA</span>';

        const movBox = document.getElementById("det-movimentado-box");
        if (falta.movimentado_cc) {
            document.getElementById("lbl-det-movimentado").innerText = `⇄ ${falta.movimentado_detalhe || "Movimentado de outro Centro de Custo"}`;
            movBox.style.display = "flex";
        } else {
            movBox.style.display = "none";
        }

        const aud = document.getElementById("det-auditoria-box");
        if (!isPend && falta.analise) {
            const l = [`<strong>Analisado por:</strong> ${falta.analise.avaliador} em ${falta.analise.respondido_em}`];
            if (falta.analise.ausencia_programada) l.push("<strong>Motivo:</strong> Ausência programada");
            else {
                if (falta.analise.autorizador_he_nome) l.push(`<strong>Autorizado por:</strong> ${falta.analise.autorizador_he_nome}`);
                if (falta.analise.cobridor) l.push(`<strong>Coberto por:</strong> ${falta.analise.cobridor}`);
                if (falta.analise.redividiu_equipe && falta.analise.qtd_pacientes) l.push(`<strong>Redimensionamento interno:</strong> ${falta.analise.qtd_pacientes} pac / ${falta.analise.qtd_colaboradores} colab`);
                if (falta.analise.justificativa_nao_redimensionada) l.push(`<strong>Adequação:</strong> ${falta.analise.justificativa_nao_redimensionada}`);
            }
            aud.innerHTML = l.join("<br>"); aud.style.display = "block";
        } else aud.style.display = "none";

        document.getElementById("det-acoes-bar").style.display = isPend ? "flex" : "none";
        document.getElementById("det-acoes-analisada-bar").style.display = !isPend ? "flex" : "none";
        toggleDesfazerBox(false);
        toggleMoverCCBox(false);

        const btnIniciar = document.getElementById("btn-iniciar-analise-det");
        btnIniciar.onclick = (e) => {
            if (e) {
                e.preventDefault();
                e.stopPropagation();
            }
            const idAlvo = falta.id;
            fecharModalDetalhesOcorrencia();
            abrirModalAnalise(idAlvo);
        };
        document.getElementById("modal-detalhes-ocorrencia").style.display = "flex";
    }
    function fecharModalDetalhesOcorrencia() {
        document.getElementById("modal-detalhes-ocorrencia").style.display = "none";
        toggleMoverCCBox(false);
        toggleDesfazerBox(false);
    }

    async function toggleMoverCCBox(exibir) {
        const box = document.getElementById("det-mover-cc-box");
        if (!exibir) { box.style.display = "none"; return; }
        box.style.display = "block";
        document.getElementById("input-busca-cc-destino").value = "";
        const ccs = await garantirCCsCarregados();
        renderizarOpcoesCCDestino(ccs);
    }
    function renderizarOpcoesCCDestino(lista) {
        const atual = ocorrenciaDetalheAtual?.codigo_cc || "";
        document.getElementById("select-cc-destino").innerHTML = '<option value="">Selecione o destino...</option>' + lista.filter(c => c.codigo_cc !== atual).map(c => `<option value="${c.id}">${c.codigo_cc} - ${c.nome}</option>`).join("");
    }
    function filtrarSelectCCDestino() {
        const t = document.getElementById("input-busca-cc-destino").value.toLowerCase().trim();
        renderizarOpcoesCCDestino(listaCCsGlobal.filter(c => c.codigo_cc.toLowerCase().includes(t) || c.nome.toLowerCase().includes(t)));
    }
    async function confirmarMoverCentroCusto() {
        if (!ocorrenciaDetalheAtual) return;
        const selDest = document.getElementById("select-cc-destino");
        const novoCcId = parseInt(selDest.value, 10);
        if (!novoCcId) {
            marcarErroAnalise(selDest);
            mostrarToast("Selecione o destino.", true);
            return;
        }
        const res = await fetch(`/api/faltas/${ocorrenciaDetalheAtual.id}/mover-cc`, { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ centro_custo_id: novoCcId, novo_centro_custo_id: novoCcId }) });
        const d = await res.json(); mostrarToast(d.mensagem, !d.sucesso);
        if (d.sucesso) { fecharModalDetalhesOcorrencia(); await carregarFaltas(); await carregarMetricasRoot(); }
    }

    async function abrirModalPuxarColaborador() {
        ocorrenciaExternaSelecionada = null;
        document.getElementById("input-busca-externa").value = "";
        document.getElementById("box-destino-puxar").style.display = "none";
        document.getElementById("lista-ocorrencias-externas").innerHTML = '<div style="text-align:center;color:#64748b;padding:18px;">Digite ao menos 2 caracteres.</div>';
        document.getElementById("modal-puxar-colaborador").style.display = "flex";
    }
    function fecharModalPuxarColaborador() { document.getElementById("modal-puxar-colaborador").style.display = "none"; }
    function buscarOcorrenciasExternasDebounced() {
        clearTimeout(timerBuscaExterna);
        const t = document.getElementById("input-busca-externa").value.trim();
        if (t.length < 2) return;
        timerBuscaExterna = setTimeout(async () => {
            const res = await fetch(`/api/ocorrencias/buscar-externa?q=${encodeURIComponent(t)}`);
            const data = await res.json();
            const itens = data.ocorrencias || data.faltas || [];
            document.getElementById("lista-ocorrencias-externas").innerHTML = itens.length
                ? itens.map(f => `<div class="detalhe-item" style="cursor:pointer;display:flex;justify-content:space-between;align-items:center;" onclick='selecionarOcorrenciaExterna(${JSON.stringify(f)})'><div><strong>${f.cracha} - ${f.colaborador_nome}</strong><br><span style="font-size:0.75rem;color:#64748b;">${f.qtd_faltas} falta(s) (${f.qtd_pendentes} pendente(s), ${f.qtd_analisadas} analisada(s)) • ${f.codigo_cc} - ${f.centro_custo}</span></div><button type="button" class="btn btn-primary btn-sm">Selecionar</button></div>`).join("")
                : '<div style="text-align:center;color:#64748b;padding:16px;">Nenhuma ocorrência encontrada.</div>';
        }, 250);
    }
    async function selecionarOcorrenciaExterna(f) {
        ocorrenciaExternaSelecionada = f;
        document.getElementById("lbl-resumo-puxar").innerHTML = `Trazer <strong>${f.cracha} - ${f.colaborador_nome}</strong> — ${f.qtd_faltas} falta(s) (${f.qtd_analisadas} analisada(s) serão desfeitas e voltarão para Pendente):`;
        document.getElementById("box-destino-puxar").style.display = "block";
        let ccs = [];
        try { const r = await fetch("/api/centros-custo/transferencia"); if (r.ok) { const d = await r.json(); ccs = d.centros_custo || []; } } catch (e) {}
        if (!ccs.length) ccs = await garantirCCsCarregados();
        document.getElementById("select-meu-cc-destino").innerHTML = ccs.map(c => `<option value="${c.id}">${c.codigo_cc} - ${c.nome}</option>`).join("");
    }
    function cancelarSelecaoPuxar() { ocorrenciaExternaSelecionada = null; document.getElementById("box-destino-puxar").style.display = "none"; }
    async function confirmarPuxarColaborador() {
        if (!ocorrenciaExternaSelecionada) return;
        const destinoId = parseInt(document.getElementById("select-meu-cc-destino").value, 10);
        const res = await fetch(`/api/faltas/${ocorrenciaExternaSelecionada.id}/mover-cc`, { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ centro_custo_id: destinoId, novo_centro_custo_id: destinoId }) });
        const d = await res.json(); mostrarToast(d.mensagem, !d.sucesso);
        if (d.sucesso) { fecharModalPuxarColaborador(); await carregarFaltas(); await carregarMetricasRoot(); }
    }

    // =========================================================================
    // MODAL ANÁLISE OPERACIONAL
    // =========================================================================
    async function abrirModalAnalise(id) {
        const falta = listaFaltasCache.find(i => i.id === id);
        if (!falta) return;

        limparTodosErrosAnalise();
        const formEl = document.getElementById("form-analise-falta");
        if (formEl) formEl.reset();

        document.getElementById("analise-ocorrencia-id").value = falta.id;
        document.getElementById("analise-faltante-id").value = falta.colaborador_id || "";
        document.getElementById("analise-faltante-cc-codigo").value = falta.codigo_cc || "";
        document.getElementById("hidden-autorizador-he-nome").value = "";
        dataOcorrenciaAtual = falta.data_ocorrencia || "";
        faltanteCrachaAtual = falta.cracha || "";
        document.getElementById("modal-subtitulo").innerText = `${falta.colaborador_nome} (${falta.cracha}) • ${falta.data_ocorrencia}`;

        autorizadorHeSelecionadoAtual = "";
        listaCCsRemanejadosFalta = [];
        renderizarListaCCsRemanejadosFalta();
        limparCobridorSelecionado();

        document.getElementById("bloco-pergunta-3a").style.display = "none";
        document.getElementById("box-select-autorizador").style.display = "none";
        document.getElementById("bloco-pergunta-3b").style.display = "none";
        document.getElementById("box-origem-cobertura").style.display = "none";
        document.getElementById("box-adequacao-interno").style.display = "none";
        document.getElementById("box-adequacao-remanejamento").style.display = "none";
        document.getElementById("input-filtro-cc-remanejamento").value = "";

        irStepAnalise(1);

        const modalAnaliseEl = document.getElementById("modal-analise");
        modalAnaliseEl.style.display = "flex";

        carregarListasAutorizacaoFaltas();

        if (listaCCsGlobal.length > 0) {
            renderizarSelectCCRemanejamento(listaCCsGlobal);
        } else {
            garantirCCsCarregados().then(ccs => renderizarSelectCCRemanejamento(ccs));
        }
    }

    function fecharModalAnalise() {
        limparTodosErrosAnalise();
        document.getElementById("modal-analise").style.display = "none";
    }

    function renderizarSelectCCRemanejamento(lista) {
        const atualCodigo = document.getElementById("analise-faltante-cc-codigo")?.value || "";
        const sel = document.getElementById("select-cc-origem-remanejamento");
        if (!sel) return;
        sel.innerHTML = '<option value="">Selecione o Centro de Custo de origem...</option>' +
            lista
                .filter(c => c.codigo_cc !== atualCodigo)
                .map(c => `<option value="${c.id}" data-label="${c.codigo_cc} - ${c.nome}">${c.codigo_cc} - ${c.nome}</option>`)
                .join("");
    }

    function filtrarSelectCCRemanejamento() {
        const termo = (document.getElementById("input-filtro-cc-remanejamento")?.value || "").toLowerCase().trim();
        const filtrados = termo
            ? listaCCsGlobal.filter(c => c.codigo_cc.toLowerCase().includes(termo) || c.nome.toLowerCase().includes(termo))
            : listaCCsGlobal;
        renderizarSelectCCRemanejamento(filtrados);
    }

    function adicionarCCRemanejamentoFalta() {
        const qtdInput = document.getElementById("input-qtd-colab-remanejado");
        const selCC = document.getElementById("select-cc-origem-remanejamento");
        const qtd = parseInt(qtdInput?.value || "0", 10);
        const ccId = parseInt(selCC?.value || "0", 10);
        const ccLabel = selCC?.options[selCC.selectedIndex]?.getAttribute("data-label") || "";

        if (qtd < 1) {
            marcarErroAnalise(qtdInput);
            mostrarToast("Informe a quantidade de colaboradores (mínimo 1).", true);
            return;
        }
        if (!ccId || !ccLabel) {
            marcarErroAnalise(selCC);
            mostrarToast("Selecione um Centro de Custo de origem.", true);
            return;
        }

        const existente = listaCCsRemanejadosFalta.find(item => item.cc_id === ccId);
        if (existente) {
            existente.qtd += qtd;
        } else {
            listaCCsRemanejadosFalta.push({
                cc_id: ccId,
                cc_label: ccLabel,
                qtd: qtd
            });
        }

        qtdInput.value = "1";
        selCC.value = "";
        limparErroAnalise(qtdInput);
        limparErroAnalise(selCC);
        renderizarListaCCsRemanejadosFalta();
    }

    function removerCCRemanejamentoFalta(idx) {
        listaCCsRemanejadosFalta.splice(idx, 1);
        renderizarListaCCsRemanejadosFalta();
    }

    function renderizarListaCCsRemanejadosFalta() {
        const wrap = document.getElementById("wrap-lista-ccs-remanejados");
        const listEl = document.getElementById("lista-ccs-remanejados");
        const lblTotal = document.getElementById("lbl-total-colab-remanejados");
        if (!wrap || !listEl) return;

        if (!listaCCsRemanejadosFalta.length) {
            wrap.style.display = "none";
            listEl.innerHTML = "";
            return;
        }

        const totalColab = listaCCsRemanejadosFalta.reduce((acc, item) => acc + item.qtd, 0);
        if (lblTotal) {
            lblTotal.innerText = `Total: ${totalColab} colab.`;
        }

        wrap.style.display = "block";
        listEl.innerHTML = listaCCsRemanejadosFalta.map((item, idx) => `
            <div style="display:flex; align-items:center; justify-content:space-between; gap:10px; padding:8px 12px; border-radius:10px; background:#f8fafc; border:1px solid #cbd5e1; max-width:100%; box-sizing:border-box;">
                <div style="font-size:0.82rem; color:#0f172a; min-width:0; word-break:break-word;">
                    <strong>${item.qtd} colab.</strong> • ${item.cc_label}
                </div>
                <button type="button" class="btn btn-danger btn-sm" style="padding:3px 9px; font-size:0.75rem; flex-shrink:0;" onclick="removerCCRemanejamentoFalta(${idx})" title="Excluir Centro de Custo">
                    Excluir
                </button>
            </div>
        `).join("");
    }

    function atualizarBarraProgressoAnalise(step, pctCustom = null, labelCustom = null) {
        const map = { 1: 25, 2: 50, 3: 75, 4: 100 };
        const pct = pctCustom ?? map[step] ?? 25;
        document.getElementById("lbl-progresso-etapa").innerText = labelCustom || `Etapa ${step} de 4`;
        document.getElementById("lbl-progresso-pct").innerText = `${pct}% concluído`;
        document.getElementById("barra-progresso-fill").style.width = `${pct}%`;
    }

    function irStepAnalise(step) {
        limparTodosErrosAnalise();
        [1, 2, 3, 4].forEach(i => document.getElementById(`an-step-pane-${i}`)?.classList.toggle("active", i === step));
        if (step === 1) atualizarAcaoStep1();
        else if (step === 3) atualizarSubpergunta3a();
        else if (step === 4) {
            atualizarDetalhesStep4();
            atualizarBarraProgressoAnalise(4);
        } else {
            atualizarBarraProgressoAnalise(step);
        }
    }

    // ETAPA 1
    function atualizarAcaoStep1() {
        const q1 = document.querySelector('input[name="q_programada"]:checked');
        const isSim = q1?.value === "1";
        document.getElementById("btn-analise-step1-next").style.display = isSim ? "none" : "inline-flex";
        document.getElementById("btn-step1-salvar").style.display = isSim ? "inline-flex" : "none";
        atualizarBarraProgressoAnalise(1, isSim ? 100 : 25, isSim ? "Etapa 1 • Pronta para finalizar" : "Etapa 1 de 4");
    }

    function avancarDoStep1() {
        const q1 = document.querySelector('input[name="q_programada"]:checked');
        if (!q1) {
            marcarErroAnalise("grid-q-programada");
            mostrarToast("Selecione Sim ou Não.", true);
            return;
        }
        if (q1.value === "1") {
            salvarAnaliseCompleta();
            return;
        }
        irStepAnalise(2);
    }

    // ETAPA 2
    function avancarDoStep2() {
        if (!document.querySelector('input[name="q_comunicada"]:checked')) {
            marcarErroAnalise("grid-q-comunicada");
            mostrarToast("Selecione Sim ou Não.", true);
            return;
        }
        irStepAnalise(3);
    }

    // ETAPA 3
    function atualizarSubpergunta3a() {
        const q3 = document.querySelector('input[name="q_aut_he"]:checked');
        const bloco3a = document.getElementById("bloco-pergunta-3a");

        if (q3?.value === "1") {
            bloco3a.style.display = "block";
            aoMudarTipoAutorizador();
        } else {
            bloco3a.style.display = "none";
            autorizadorHeSelecionadoAtual = "";
            document.getElementById("hidden-autorizador-he-nome").value = "";
            limparCobridorSelecionado();
            document.getElementById("btn-step3-next").style.display = "inline-flex";
            document.getElementById("btn-step3-salvar").style.display = "none";
            atualizarBarraProgressoAnalise(3, 75, "Etapa 3 de 4");
        }
    }

    async function aoMudarTipoAutorizador() {
        const tipoAut = document.querySelector('input[name="q_tipo_autorizador"]:checked')?.value || "";
        const boxSelect = document.getElementById("box-select-autorizador");
        const selectEl = document.getElementById("select-autorizador-he");
        const hiddenEl = document.getElementById("hidden-autorizador-he-nome");
        const lblSelect = document.getElementById("lbl-select-autorizador");

        if (!tipoAut) {
            boxSelect.style.display = "none";
            document.getElementById("bloco-pergunta-3b").style.display = "none";
            document.getElementById("btn-step3-next").style.display = "inline-flex";
            document.getElementById("btn-step3-salvar").style.display = "none";
            return;
        }

        if (tipoAut === "COORDENACAO") {
            await carregarListasAutorizacaoFaltas();
        }

        const candidato = (selectEl.value || hiddenEl.value || autorizadorHeSelecionadoAtual).trim();
        const lista = tipoAut === "PLANTAO_ADM" ? LISTA_PLANTAO_ADM : LISTA_COORDENACAO;
        lblSelect.innerText = tipoAut === "PLANTAO_ADM"
            ? "Selecione quem autorizou (Plantão Administrativo) *"
            : "Selecione quem autorizou (GER/COORD/SUP) *";

        selectEl.innerHTML = '<option value="">Selecione...</option>' +
            lista.map(nome => `<option value="${nome}">${nome}</option>`).join("");

        if (candidato && lista.includes(candidato)) {
            selectEl.value = candidato;
            hiddenEl.value = candidato;
            autorizadorHeSelecionadoAtual = candidato;
        } else {
            selectEl.value = "";
            hiddenEl.value = "";
            autorizadorHeSelecionadoAtual = "";
        }

        boxSelect.style.display = "block";
        aoSelecionarAutorizador();
    }

    function aoSelecionarAutorizador() {
        const selectEl = document.getElementById("select-autorizador-he");
        const nomeAut = (selectEl?.value || "").trim();
        autorizadorHeSelecionadoAtual = nomeAut;
        document.getElementById("hidden-autorizador-he-nome").value = nomeAut;
        const bloco3b = document.getElementById("bloco-pergunta-3b");

        if (!nomeAut) {
            bloco3b.style.display = "none";
            document.getElementById("btn-step3-next").style.display = "inline-flex";
            document.getElementById("btn-step3-salvar").style.display = "none";
            return;
        }

        bloco3b.style.display = "block";
        atualizarCampoCobridor3a();
    }

    function atualizarCampoCobridor3a() {
        const q3b = document.querySelector('input[name="q_cons_he"]:checked');
        const isSim = q3b?.value === "1";

        if (!isSim) limparCobridorSelecionado();
        document.getElementById("box-origem-cobertura").style.display = isSim ? "block" : "none";
        document.getElementById("btn-step3-next").style.display = isSim ? "none" : "inline-flex";
        document.getElementById("btn-step3-salvar").style.display = isSim ? "inline-flex" : "none";
        atualizarBarraProgressoAnalise(3, isSim ? 100 : 75, isSim ? "Etapa 3 • Cobertura confirmada" : "Etapa 3 de 4");
    }

    function obterNomeAutorizadorAtivo() {
        const selVal = (document.getElementById("select-autorizador-he")?.value || "").trim();
        const hidVal = (document.getElementById("hidden-autorizador-he-nome")?.value || "").trim();
        return selVal || hidVal || (autorizadorHeSelecionadoAtual || "").trim();
    }

    function avancarDoStep3() {
        const q3 = document.querySelector('input[name="q_aut_he"]:checked');
        if (!q3) {
            marcarErroAnalise("grid-q-aut-he");
            mostrarToast("Selecione Sim ou Não na pergunta 3.", true);
            return;
        }

        if (q3.value === "1") {
            const tipoAut = document.querySelector('input[name="q_tipo_autorizador"]:checked');
            if (!tipoAut) {
                marcarErroAnalise("grid-q-tipo-autorizador");
                mostrarToast("Selecione Plantão Administrativo ou GER/COORD/SUP.", true);
                return;
            }
            const nomeAut = obterNomeAutorizadorAtivo();
            if (!nomeAut) {
                marcarErroAnalise("select-autorizador-he");
                mostrarToast("Selecione o nome de quem autorizou.", true);
                return;
            }
            const q3b = document.querySelector('input[name="q_cons_he"]:checked');
            if (!q3b) {
                marcarErroAnalise("grid-q-cons-he");
                mostrarToast("Informe se conseguiu cobertura para esta ausência.", true);
                return;
            }
            if (q3b.value === "1") {
                salvarAnaliseCompleta();
                return;
            }
        }

        irStepAnalise(4);
    }

    // ETAPA 4
    function atualizarDetalhesStep4() {
        const tipoAdeq = document.querySelector('input[name="q_tipo_adequacao"]:checked')?.value || "";
        document.getElementById("box-adequacao-interno").style.display = tipoAdeq === "INTERNO" ? "block" : "none";
        document.getElementById("box-adequacao-remanejamento").style.display = tipoAdeq === "REMANEJAMENTO" ? "block" : "none";
    }

    function buscarCobridorDebounced() {
        clearTimeout(timerBuscaCobridor);
        const t = document.getElementById("input-busca-cobridor").value.trim();
        const box = document.getElementById("lista-resultados-cobridor");
        if (t.length < 2) { box.style.display = "none"; return; }
        timerBuscaCobridor = setTimeout(async () => {
            const res = await fetch(`/api/colaboradores/buscar?q=${encodeURIComponent(t)}&data=${encodeURIComponent(dataOcorrenciaAtual)}`);
            const d = await res.json();
            const fId = parseInt(document.getElementById("analise-faltante-id").value || "0", 10);
            const list = (d.colaboradores || []).filter(c => c.id !== fId && c.cracha !== faltanteCrachaAtual);
            box.innerHTML = list.length ? list.map(c => `<div class="autocomplete-item" onclick='selecionarCobridor(${JSON.stringify(c)})'><strong>${c.cracha} - ${c.nome}</strong><span>${c.codigo_cc} - ${c.centro_custo}</span></div>`).join("") : '<div class="autocomplete-item"><span>Nenhum encontrado.</span></div>';
            box.style.display = "block";
        }, 250);
    }

    function selecionarCobridor(c) {
        cobridorSelecionadoObj = c;
        document.getElementById("cobridor-colaborador-id").value = c.id;
        document.getElementById("lbl-cobridor-nome").innerText = `${c.cracha} — ${c.nome}`;
        document.getElementById("lbl-cobridor-cc").innerText = `${c.codigo_cc} - ${c.centro_custo}`;
        const inp = document.getElementById("input-busca-cobridor");
        limparErroAnalise(inp);
        inp.style.display = "none";
        document.getElementById("lista-resultados-cobridor").style.display = "none";
        document.getElementById("card-cobridor-selecionado").style.display = "flex";
    }

    function limparCobridorSelecionado() {
        cobridorSelecionadoObj = null;
        document.getElementById("cobridor-colaborador-id").value = "";
        const inp = document.getElementById("input-busca-cobridor");
        if (inp) { inp.value = ""; inp.style.display = "block"; }
        document.getElementById("lista-resultados-cobridor").style.display = "none";
        document.getElementById("card-cobridor-selecionado").style.display = "none";
    }

    async function salvarAnaliseCompleta() {
        limparTodosErrosAnalise();
        const q1 = document.querySelector('input[name="q_programada"]:checked');
        if (!q1) {
            irStepAnalise(1);
            marcarErroAnalise("grid-q-programada");
            mostrarToast("Selecione Sim ou Não na pergunta 1.", true);
            return;
        }

        const prog = q1.value === "1";
        const payload = {
            ocorrencia_id: parseInt(document.getElementById("analise-ocorrencia-id").value, 10),
            ausencia_programada: prog
        };

        if (!prog) {
            const q2 = document.querySelector('input[name="q_comunicada"]:checked');
            const q3 = document.querySelector('input[name="q_aut_he"]:checked');
            if (!q2) {
                irStepAnalise(2);
                marcarErroAnalise("grid-q-comunicada");
                mostrarToast("Responda se a falta foi comunicada com 2h de antecedência.", true);
                return;
            }
            if (!q3) {
                irStepAnalise(3);
                marcarErroAnalise("grid-q-aut-he");
                mostrarToast("Responda se foi autorizado horas extras.", true);
                return;
            }

            const autHe = q3.value === "1";
            const tipoAut = autHe ? (document.querySelector('input[name="q_tipo_autorizador"]:checked')?.value || null) : null;
            const autNome = autHe ? obterNomeAutorizadorAtivo() : null;
            const consHe = autHe ? document.querySelector('input[name="q_cons_he"]:checked')?.value === "1" : false;

            if (autHe && !tipoAut) {
                irStepAnalise(3);
                marcarErroAnalise("grid-q-tipo-autorizador");
                mostrarToast("Selecione Plantão Administrativo ou GER/COORD/SUP.", true);
                return;
            }
            if (autHe && !autNome) {
                irStepAnalise(3);
                marcarErroAnalise("select-autorizador-he");
                mostrarToast("Selecione o nome de quem autorizou na Etapa 3.", true);
                return;
            }

            if (autHe && consHe) {
                if (!cobridorSelecionadoObj) {
                    irStepAnalise(3);
                    marcarErroAnalise("input-busca-cobridor");
                    mostrarToast("Selecione quem cobriu a ausência.", true);
                    return;
                }
                Object.assign(payload, {
                    comunicada_2h_antecedencia: q2.value === "1",
                    autorizado_hora_extra: true,
                    tipo_autorizador_he: tipoAut,
                    autorizador_he_nome: autNome,
                    conseguiu_he_cobertura: true,
                    cobridor_colaborador_id: cobridorSelecionadoObj.id
                });
            } else {
                const tipoAdeq = document.querySelector('input[name="q_tipo_adequacao"]:checked')?.value || "";
                if (!tipoAdeq) {
                    marcarErroAnalise("grid-q-tipo-adequacao");
                    mostrarToast("Selecione Redimensionamento interno ou Remanejamento entre setores.", true);
                    return;
                }

                if (tipoAdeq === "INTERNO") {
                    const inpPac = document.getElementById("input-qtd-pacientes");
                    const inpCol = document.getElementById("input-qtd-colaboradores");
                    const qtdP = parseInt(inpPac.value || "0", 10);
                    const qtdC = parseInt(inpCol.value || "0", 10);
                    if (qtdP < 1) {
                        marcarErroAnalise(inpPac);
                        mostrarToast("Informe o número de pacientes.", true);
                        return;
                    }
                    if (qtdC < 1) {
                        marcarErroAnalise(inpCol);
                        mostrarToast("Informe o número de colaboradores.", true);
                        return;
                    }
                    Object.assign(payload, {
                        comunicada_2h_antecedencia: q2.value === "1",
                        autorizado_hora_extra: autHe,
                        tipo_autorizador_he: tipoAut,
                        autorizador_he_nome: autNome,
                        conseguiu_he_cobertura: false,
                        redividiu_equipe: true,
                        qtd_pacientes: qtdP,
                        qtd_colaboradores: qtdC,
                        justificativa_nao_redimensionada: null
                    });
                } else {
                    if (!listaCCsRemanejadosFalta.length) {
                        marcarErroAnalise("select-cc-origem-remanejamento");
                        mostrarToast("Adicione pelo menos um Centro de Custo de origem.", true);
                        return;
                    }

                    const totalColabRem = listaCCsRemanejadosFalta.reduce((acc, item) => acc + item.qtd, 0);
                    const detalhesCCs = listaCCsRemanejadosFalta
                        .map(item => `${item.qtd} colab. de ${item.cc_label}`)
                        .join("; ");

                    Object.assign(payload, {
                        comunicada_2h_antecedencia: q2.value === "1",
                        autorizado_hora_extra: autHe,
                        tipo_autorizador_he: tipoAut,
                        autorizador_he_nome: autNome,
                        conseguiu_he_cobertura: false,
                        redividiu_equipe: false,
                        qtd_pacientes: null,
                        qtd_colaboradores: totalColabRem,
                        cc_origem_remanejamento_id: listaCCsRemanejadosFalta[0].cc_id,
                        remanejamentos_setores: listaCCsRemanejadosFalta,
                        justificativa_nao_redimensionada: `Remanejamento entre setores (${totalColabRem} colab.): ${detalhesCCs}`
                    });
                }
            }
        }

        const res = await fetch("/api/analisar-falta", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });
        const d = await res.json();
        if (res.ok && d.sucesso) {
            mostrarToast(d.mensagem);
            fecharModalAnalise();
            await carregarFaltas();
            await carregarMetricasRoot();
        } else {
            mostrarToast(d.mensagem || "Erro ao salvar.", true);
        }
    }

    document.addEventListener("DOMContentLoaded", () => {
        carregarListasAutorizacaoFaltas();
    });
</script>
```

### Arquivo: `migrations/env.py`
```python
from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.models.models import Base

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Aponta diretamente para os metadados dos seus models
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
```

### Arquivo: `migrations/versions/00f4c8b5c0dd_descricao_da_sua_mudanca.py`
```python
"""descricao_da_sua_mudanca

Revision ID: 00f4c8b5c0dd
Revises: 53a44ee5501e
Create Date: 2026-12-02 11:44:34.172424

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '00f4c8b5c0dd'
down_revision: Union[str, Sequence[str], None] = '53a44ee5501e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('cargos', 'codigo_cargo_soldado')
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('cargos', sa.Column('codigo_cargo_soldado', sa.VARCHAR(length=30), autoincrement=False, nullable=False))
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/0b17c4921c72_adicionando_tabela_de_perfils.py`
```python
"""Adicionando tabela de perfils

Revision ID: 0b17c4921c72
Revises: 1ae9e8d9cf75
Create Date: 2026-11-30 14:18:44.312513

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0b17c4921c72'
down_revision: Union[str, Sequence[str], None] = '1ae9e8d9cf75'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('mapa_assistencial_unidades_config',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('nome_unidade', sa.String(length=180), nullable=False),
    sa.Column('ativo_mapa', sa.Boolean(), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_mapa_assistencial_unidades_config_nome_unidade'), 'mapa_assistencial_unidades_config', ['nome_unidade'], unique=True)
    op.create_index('ix_mapa_un_cfg_ativo', 'mapa_assistencial_unidades_config', ['ativo_mapa'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index('ix_mapa_un_cfg_ativo', table_name='mapa_assistencial_unidades_config')
    op.drop_index(op.f('ix_mapa_assistencial_unidades_config_nome_unidade'), table_name='mapa_assistencial_unidades_config')
    op.drop_table('mapa_assistencial_unidades_config')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/0c9a5a6472af_adiciona_ausencia_programada_e_.py`
```python
"""adiciona_ausencia_programada_e_justificativa

Revision ID: 0c9a5a6472af
Revises: c68163c9383c
Create Date: 2026-11-18 15:42:35.989729

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0c9a5a6472af'
down_revision: Union[str, Sequence[str], None] = 'c68163c9383c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('analises_faltas', sa.Column('ausencia_programada', sa.Boolean(), server_default=sa.text('false'), nullable=False))
    op.add_column('analises_faltas', sa.Column('justificativa_nao_redimensionada', sa.Text(), nullable=True))
    op.alter_column('analises_faltas', 'comunicada_2h_antecedencia',
               existing_type=sa.BOOLEAN(),
               nullable=True)
    op.alter_column('analises_faltas', 'foi_troca_folga',
               existing_type=sa.BOOLEAN(),
               nullable=True)
    op.alter_column('analises_faltas', 'autorizado_hora_extra',
               existing_type=sa.BOOLEAN(),
               nullable=True)
    op.alter_column('analises_faltas', 'conseguiu_he_cobertura',
               existing_type=sa.BOOLEAN(),
               nullable=True)
    op.alter_column('analises_faltas', 'redividiu_equipe',
               existing_type=sa.BOOLEAN(),
               nullable=True)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.alter_column('analises_faltas', 'redividiu_equipe',
               existing_type=sa.BOOLEAN(),
               nullable=False)
    op.alter_column('analises_faltas', 'conseguiu_he_cobertura',
               existing_type=sa.BOOLEAN(),
               nullable=False)
    op.alter_column('analises_faltas', 'autorizado_hora_extra',
               existing_type=sa.BOOLEAN(),
               nullable=False)
    op.alter_column('analises_faltas', 'foi_troca_folga',
               existing_type=sa.BOOLEAN(),
               nullable=False)
    op.alter_column('analises_faltas', 'comunicada_2h_antecedencia',
               existing_type=sa.BOOLEAN(),
               nullable=False)
    op.drop_column('analises_faltas', 'justificativa_nao_redimensionada')
    op.drop_column('analises_faltas', 'ausencia_programada')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/0d0af4141574_tabela_adicionada.py`
```python
""" Tabela adicionada

Revision ID: 0d0af4141574
Revises: e08f6a1599d7
Create Date: 2026-11-30 16:18:18.746505

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0d0af4141574'
down_revision: Union[str, Sequence[str], None] = 'e08f6a1599d7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('condutas_assistenciais_catalogo',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('codigo', sa.String(length=60), nullable=False),
    sa.Column('nome', sa.String(length=120), nullable=False),
    sa.Column('tipo_complemento', sa.String(length=25), nullable=False),
    sa.Column('ordem', sa.Integer(), nullable=False),
    sa.Column('ativo', sa.Boolean(), nullable=False),
    sa.Column('criado_em', sa.DateTime(timezone=True), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.CheckConstraint("tipo_complemento IN ('NENHUM', 'SETORES_ORIGEM', 'TEXTO_LIVRE')", name='ck_conduta_cat_complemento'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('codigo'),
    sa.UniqueConstraint('nome')
    )
    op.create_index('ix_conduta_cat_ativo_ordem', 'condutas_assistenciais_catalogo', ['ativo', 'ordem'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index('ix_conduta_cat_ativo_ordem', table_name='condutas_assistenciais_catalogo')
    op.drop_table('condutas_assistenciais_catalogo')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/1ae9e8d9cf75_adicionando_tabelas_novas.py`
```python
"""Adicionando tabelas novas

Revision ID: 1ae9e8d9cf75
Revises: b2d52a06db31
Create Date: 2026-11-27 15:19:13.080552

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1ae9e8d9cf75'
down_revision: Union[str, Sequence[str], None] = 'b2d52a06db31'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('coordenadores_supervisores',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('nome', sa.String(length=150), nullable=False),
    sa.Column('cargo_funcao', sa.String(length=80), nullable=False),
    sa.Column('ativo', sa.Boolean(), nullable=False),
    sa.Column('criado_em', sa.DateTime(timezone=True), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('nome')
    )
    op.create_index('ix_coord_sup_ativo_nome', 'coordenadores_supervisores', ['ativo', 'nome'], unique=False)
    op.create_table('leitos_fisicos_unidades',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('codigo_cc', sa.String(length=30), nullable=True),
    sa.Column('nome_setor', sa.String(length=180), nullable=False),
    sa.Column('setor_normalizado', sa.String(length=180), nullable=False),
    sa.Column('qtd_leitos', sa.Integer(), nullable=False),
    sa.Column('qtd_leitos_pcp', sa.Integer(), nullable=False),
    sa.Column('total_leitos', sa.Integer(), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('nome_setor')
    )
    op.create_index('ix_leitos_fisicos_codigo_cc', 'leitos_fisicos_unidades', ['codigo_cc'], unique=False)
    op.create_index('ix_leitos_fisicos_setor_norm', 'leitos_fisicos_unidades', ['setor_normalizado'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index('ix_leitos_fisicos_setor_norm', table_name='leitos_fisicos_unidades')
    op.drop_index('ix_leitos_fisicos_codigo_cc', table_name='leitos_fisicos_unidades')
    op.drop_table('leitos_fisicos_unidades')
    op.drop_index('ix_coord_sup_ativo_nome', table_name='coordenadores_supervisores')
    op.drop_table('coordenadores_supervisores')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/323dd5ffe0b4_ajuste_em_tabelas.py`
```python
"""Ajuste  em tabelas

Revision ID: 323dd5ffe0b4
Revises: acb790bb9203
Create Date: 2026-11-25 14:00:49.220272

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '323dd5ffe0b4'
down_revision: Union[str, Sequence[str], None] = 'acb790bb9203'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('censo_internacao_unidades',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('nome_unidade', sa.String(length=180), nullable=False),
    sa.Column('qtd_internacao', sa.Integer(), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_censo_internacao_atualizado_em', 'censo_internacao_unidades', ['atualizado_em'], unique=False)
    op.create_index(op.f('ix_censo_internacao_unidades_nome_unidade'), 'censo_internacao_unidades', ['nome_unidade'], unique=True)
    op.create_table('programacoes_assistenciais',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('nome_unidade', sa.String(length=180), nullable=False),
    sa.Column('gestor_id', sa.Integer(), nullable=False),
    sa.Column('data_programacao', sa.Date(), nullable=False),
    sa.Column('turno', sa.String(length=15), nullable=False),
    sa.Column('qtd_colaboradores_programados', sa.Integer(), nullable=False),
    sa.Column('leitos_fisicos', sa.Integer(), nullable=False),
    sa.Column('leitos_bloqueados', sa.Integer(), nullable=False),
    sa.Column('qtd_emprestados', sa.Integer(), nullable=False),
    sa.Column('qtd_recebidos', sa.Integer(), nullable=False),
    sa.Column('qtd_colaboradores_efetivos', sa.Integer(), nullable=False),
    sa.Column('pacientes_internados', sa.Integer(), nullable=False),
    sa.Column('leitos_operacionais', sa.Integer(), nullable=False),
    sa.Column('leitos_vagos', sa.Integer(), nullable=False),
    sa.Column('taxa_ocupacao', sa.Numeric(precision=6, scale=2), nullable=False),
    sa.Column('pacientes_por_colaborador', sa.Numeric(precision=6, scale=2), nullable=False),
    sa.Column('leitos_por_colaborador', sa.Numeric(precision=6, scale=2), nullable=False),
    sa.Column('observacao', sa.Text(), nullable=True),
    sa.Column('criado_em', sa.DateTime(timezone=True), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.CheckConstraint("turno IN ('DIURNO', 'NOTURNO')", name='ck_prog_turno'),
    sa.CheckConstraint('leitos_bloqueados >= 0', name='ck_prog_leitos_bloq'),
    sa.CheckConstraint('leitos_fisicos >= 0', name='ck_prog_leitos_fisicos'),
    sa.CheckConstraint('qtd_colaboradores_programados >= 0', name='ck_prog_colab_prog'),
    sa.ForeignKeyConstraint(['gestor_id'], ['usuarios.id'], ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('nome_unidade', 'data_programacao', 'turno', name='uq_prog_assistencial_unidade_data_turno')
    )
    op.create_index('ix_prog_assistencial_data_turno', 'programacoes_assistenciais', ['data_programacao', 'turno'], unique=False)
    op.create_index('ix_prog_assistencial_gestor_id', 'programacoes_assistenciais', ['gestor_id'], unique=False)
    op.create_index(op.f('ix_programacoes_assistenciais_data_programacao'), 'programacoes_assistenciais', ['data_programacao'], unique=False)
    op.create_index(op.f('ix_programacoes_assistenciais_nome_unidade'), 'programacoes_assistenciais', ['nome_unidade'], unique=False)
    op.create_table('remanejamentos_assistenciais',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('programacao_id', sa.Integer(), nullable=False),
    sa.Column('tipo', sa.String(length=20), nullable=False),
    sa.Column('quantidade', sa.Integer(), nullable=False),
    sa.Column('unidade_contraparte', sa.String(length=180), nullable=False),
    sa.CheckConstraint("tipo IN ('EMPRESTIMO', 'RECEBIMENTO')", name='ck_remanejamento_tipo'),
    sa.CheckConstraint('quantidade > 0', name='ck_remanejamento_qtd'),
    sa.ForeignKeyConstraint(['programacao_id'], ['programacoes_assistenciais.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_remanejamento_prog_id', 'remanejamentos_assistenciais', ['programacao_id'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index('ix_remanejamento_prog_id', table_name='remanejamentos_assistenciais')
    op.drop_table('remanejamentos_assistenciais')
    op.drop_index(op.f('ix_programacoes_assistenciais_nome_unidade'), table_name='programacoes_assistenciais')
    op.drop_index(op.f('ix_programacoes_assistenciais_data_programacao'), table_name='programacoes_assistenciais')
    op.drop_index('ix_prog_assistencial_gestor_id', table_name='programacoes_assistenciais')
    op.drop_index('ix_prog_assistencial_data_turno', table_name='programacoes_assistenciais')
    op.drop_table('programacoes_assistenciais')
    op.drop_index(op.f('ix_censo_internacao_unidades_nome_unidade'), table_name='censo_internacao_unidades')
    op.drop_index('ix_censo_internacao_atualizado_em', table_name='censo_internacao_unidades')
    op.drop_table('censo_internacao_unidades')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/33872a169e5d_descricao_da_sua_mudanca.py`
```python
"""descricao_da_sua_mudanca

Revision ID: 33872a169e5d
Revises: fc23e2db44ee
Create Date: 2026-11-23 09:56:21.499743

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '33872a169e5d'
down_revision: Union[str, Sequence[str], None] = 'fc23e2db44ee'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('usuarios', sa.Column('session_token', sa.String(length=64), nullable=True))
    op.add_column('usuarios', sa.Column('ultimo_acesso_em', sa.DateTime(timezone=True), nullable=True))
    op.create_index(op.f('ix_usuarios_session_token'), 'usuarios', ['session_token'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index(op.f('ix_usuarios_session_token'), table_name='usuarios')
    op.drop_column('usuarios', 'ultimo_acesso_em')
    op.drop_column('usuarios', 'session_token')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/378191399618_adiciona_autorizador_he_nome.py`
```python
"""adiciona_autorizador_he_nome

Revision ID: 378191399618
Revises: 0c9a5a6472af
Create Date: 2026-11-18 16:17:43.110473

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '378191399618'
down_revision: Union[str, Sequence[str], None] = '0c9a5a6472af'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('analises_faltas', sa.Column('autorizador_he_nome', sa.String(length=150), nullable=True))
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('analises_faltas', 'autorizador_he_nome')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/45eb2eb5d846_alt.py`
```python
"""alt

Revision ID: 45eb2eb5d846
Revises: c4e3e7aaa635
Create Date: 2026-12-01 14:07:26.121493

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '45eb2eb5d846'
down_revision: Union[str, Sequence[str], None] = 'c4e3e7aaa635'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('agrupamentos_assistenciais_unidades',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('nome_unidade', sa.String(length=180), nullable=False),
    sa.Column('grupo_codigo', sa.String(length=50), nullable=False),
    sa.Column('grupo_label', sa.String(length=80), nullable=False),
    sa.Column('ordem', sa.Integer(), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_agrup_assist_grupo', 'agrupamentos_assistenciais_unidades', ['grupo_codigo'], unique=False)
    op.create_index(op.f('ix_agrupamentos_assistenciais_unidades_nome_unidade'), 'agrupamentos_assistenciais_unidades', ['nome_unidade'], unique=True)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index(op.f('ix_agrupamentos_assistenciais_unidades_nome_unidade'), table_name='agrupamentos_assistenciais_unidades')
    op.drop_index('ix_agrup_assist_grupo', table_name='agrupamentos_assistenciais_unidades')
    op.drop_table('agrupamentos_assistenciais_unidades')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/4be20ac9860f_otimizacao_indices_performance.py`
```python
"""otimizacao_indices_performance

Revision ID: 4be20ac9860f
Revises: a00e19148b00
Create Date: 2026-11-17 16:29:35.569956

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4be20ac9860f'
down_revision: Union[str, Sequence[str], None] = 'a00e19148b00'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_index('ix_analises_avaliador_id', 'analises_faltas', ['avaliador_id'], unique=False)
    op.create_index('ix_analises_respondido_em', 'analises_faltas', ['respondido_em'], unique=False)
    op.create_index('ix_centros_custo_ativo_nome', 'centros_custo', ['ativo', 'nome'], unique=False)
    op.create_index('ix_centros_custo_unidade_id', 'centros_custo', ['unidade_id'], unique=False)
    op.create_index('ix_colaboradores_cargo_id', 'colaboradores', ['cargo_id'], unique=False)
    op.create_index('ix_colaboradores_cc_ativo', 'colaboradores', ['centro_custo_id', 'ativo'], unique=False)
    op.create_index('ix_convite_cc_centro_custo_id', 'convite_centros_custo', ['centro_custo_id'], unique=False)
    op.drop_index(op.f('ix_convites_acesso_status'), table_name='convites_acesso')
    op.create_index('ix_convites_colaborador_id', 'convites_acesso', ['colaborador_id'], unique=False)
    op.create_index('ix_convites_status_criado', 'convites_acesso', ['status', 'criado_em'], unique=False)
    op.create_index('ix_logs_email_convite_id', 'logs_envio_email', ['convite_id'], unique=False)
    op.drop_index(op.f('ix_ocorrencias_cc_status'), table_name='ocorrencias_faltas')
    op.create_index('ix_ocorrencias_cc_status_data', 'ocorrencias_faltas', ['centro_custo_id', 'status', 'data_ocorrencia'], unique=False)
    op.create_index('ix_ocorrencias_status_data', 'ocorrencias_faltas', ['status', 'data_ocorrencia'], unique=False)
    op.create_index('ix_usuario_cc_centro_custo_id', 'usuario_centros_custo', ['centro_custo_id'], unique=False)
    op.create_index('ix_usuarios_role_ativo', 'usuarios', ['role', 'ativo'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index('ix_usuarios_role_ativo', table_name='usuarios')
    op.drop_index('ix_usuario_cc_centro_custo_id', table_name='usuario_centros_custo')
    op.drop_index('ix_ocorrencias_status_data', table_name='ocorrencias_faltas')
    op.drop_index('ix_ocorrencias_cc_status_data', table_name='ocorrencias_faltas')
    op.create_index(op.f('ix_ocorrencias_cc_status'), 'ocorrencias_faltas', ['centro_custo_id', 'status'], unique=False)
    op.drop_index('ix_logs_email_convite_id', table_name='logs_envio_email')
    op.drop_index('ix_convites_status_criado', table_name='convites_acesso')
    op.drop_index('ix_convites_colaborador_id', table_name='convites_acesso')
    op.create_index(op.f('ix_convites_acesso_status'), 'convites_acesso', ['status'], unique=False)
    op.drop_index('ix_convite_cc_centro_custo_id', table_name='convite_centros_custo')
    op.drop_index('ix_colaboradores_cc_ativo', table_name='colaboradores')
    op.drop_index('ix_colaboradores_cargo_id', table_name='colaboradores')
    op.drop_index('ix_centros_custo_unidade_id', table_name='centros_custo')
    op.drop_index('ix_centros_custo_ativo_nome', table_name='centros_custo')
    op.drop_index('ix_analises_respondido_em', table_name='analises_faltas')
    op.drop_index('ix_analises_avaliador_id', table_name='analises_faltas')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/521b26f418fa_adicionado_coluna_de_sexo.py`
```python
"""Adicionado coluna de  sexo

Revision ID: 521b26f418fa
Revises: 378191399618
Create Date: 2026-11-19 09:28:02.907652

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '521b26f418fa'
down_revision: Union[str, Sequence[str], None] = '378191399618'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('analises_faltas', 'turno_cobertura')
    op.add_column('colaboradores', sa.Column('sexo', sa.String(length=10), nullable=True))
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('colaboradores', 'sexo')
    op.add_column('analises_faltas', sa.Column('turno_cobertura', sa.VARCHAR(length=30), autoincrement=False, nullable=True))
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/53a44ee5501e_noca.py`
```python
"""Noca

Revision ID: 53a44ee5501e
Revises: 741035e0400a
Create Date: 2026-12-02 11:37:07.011017

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '53a44ee5501e'
down_revision: Union[str, Sequence[str], None] = '741035e0400a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('cargos', sa.Column('codigo_cargo_soldado', sa.String(length=30), nullable=True))
    op.execute("UPDATE cargos SET codigo_cargo_soldado = 'PENDENTE' WHERE codigo_cargo_soldado IS NULL")
    op.alter_column('cargos', 'codigo_cargo_soldado', nullable=False)


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('cargos', sa.Column('codigo_cargo', sa.VARCHAR(length=30), autoincrement=False, nullable=False))
    # WARNING: constraint name is None; this directive will fail as
    # rendered.  Add a name, or use a naming convention; see
    # https://alembic.sqlalchemy.org/en/latest/naming.html
    op.drop_constraint(None, 'cargos', type_='unique')
    op.create_unique_constraint(op.f('cargos_codigo_cargo_key'), 'cargos', ['codigo_cargo'], postgresql_nulls_not_distinct=False)
    op.drop_column('cargos', 'codigo_cargo_soldado')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/71024381f0ae_adiciona_pacientes_colaboradores_.py`
```python
"""adiciona_pacientes_colaboradores_redivisao

Revision ID: 71024381f0ae
Revises: f3050fd6d76a
Create Date: 2026-11-18 14:34:28.699891

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '71024381f0ae'
down_revision: Union[str, Sequence[str], None] = 'f3050fd6d76a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('analises_faltas', sa.Column('cobridor_colaborador_id', sa.Integer(), nullable=True))
    op.add_column('analises_faltas', sa.Column('cobridor_centro_custo_id', sa.Integer(), nullable=True))
    op.add_column('analises_faltas', sa.Column('qtd_pacientes', sa.Integer(), nullable=True))
    op.add_column('analises_faltas', sa.Column('qtd_colaboradores', sa.Integer(), nullable=True))
    op.create_index('ix_analises_cobridor_id', 'analises_faltas', ['cobridor_colaborador_id'], unique=False)
    op.create_foreign_key(None, 'analises_faltas', 'centros_custo', ['cobridor_centro_custo_id'], ['id'], ondelete='RESTRICT')
    op.create_foreign_key(None, 'analises_faltas', 'colaboradores', ['cobridor_colaborador_id'], ['id'], ondelete='RESTRICT')
    op.create_index('ix_colaboradores_nome', 'colaboradores', ['nome'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index('ix_colaboradores_nome', table_name='colaboradores')
    # WARNING: constraint name is None; this directive will fail as
    # rendered.  Add a name, or use a naming convention; see
    # https://alembic.sqlalchemy.org/en/latest/naming.html
    op.drop_constraint(None, 'analises_faltas', type_='foreignkey')
    # WARNING: constraint name is None; this directive will fail as
    # rendered.  Add a name, or use a naming convention; see
    # https://alembic.sqlalchemy.org/en/latest/naming.html
    op.drop_constraint(None, 'analises_faltas', type_='foreignkey')
    op.drop_index('ix_analises_cobridor_id', table_name='analises_faltas')
    op.drop_column('analises_faltas', 'qtd_colaboradores')
    op.drop_column('analises_faltas', 'qtd_pacientes')
    op.drop_column('analises_faltas', 'cobridor_centro_custo_id')
    op.drop_column('analises_faltas', 'cobridor_colaborador_id')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/741035e0400a_noca.py`
```python
"""Noca

Revision ID: 741035e0400a
Revises: 45eb2eb5d846
Create Date: 2026-12-02 09:54:53.866951

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '741035e0400a'
down_revision: Union[str, Sequence[str], None] = '45eb2eb5d846'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('solicitacoes_hora_extra',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('programacao_id', sa.Integer(), nullable=False),
    sa.Column('nome_unidade', sa.String(length=180), nullable=False),
    sa.Column('data_programacao', sa.Date(), nullable=False),
    sa.Column('turno', sa.String(length=15), nullable=False),
    sa.Column('solicitante_usuario_id', sa.Integer(), nullable=False),
    sa.Column('grupo_aprovador', sa.String(length=30), nullable=False),
    sa.Column('aprovador_nome', sa.String(length=150), nullable=False),
    sa.Column('aprovador_coordenador_id', sa.Integer(), nullable=True),
    sa.Column('aprovador_usuario_id', sa.Integer(), nullable=True),
    sa.Column('qtd_horas_extras', sa.Integer(), nullable=False),
    sa.Column('justificativas_json', sa.Text(), nullable=True),
    sa.Column('status', sa.String(length=20), nullable=False),
    sa.Column('motivo_resposta', sa.Text(), nullable=True),
    sa.Column('respondido_por_id', sa.Integer(), nullable=True),
    sa.Column('respondido_em', sa.DateTime(timezone=True), nullable=True),
    sa.Column('criado_em', sa.DateTime(timezone=True), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.CheckConstraint("status IN ('PENDENTE', 'APROVADA', 'RECUSADA')", name='ck_sol_he_status'),
    sa.CheckConstraint("turno IN ('DIURNO', 'NOTURNO')", name='ck_sol_he_turno'),
    sa.CheckConstraint('qtd_horas_extras > 0', name='ck_sol_he_qtd'),
    sa.ForeignKeyConstraint(['aprovador_coordenador_id'], ['coordenadores_supervisores.id'], ondelete='SET NULL'),
    sa.ForeignKeyConstraint(['aprovador_usuario_id'], ['usuarios.id'], ondelete='SET NULL'),
    sa.ForeignKeyConstraint(['programacao_id'], ['programacoes_assistenciais.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['respondido_por_id'], ['usuarios.id'], ondelete='SET NULL'),
    sa.ForeignKeyConstraint(['solicitante_usuario_id'], ['usuarios.id'], ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_sol_he_aprovador_status', 'solicitacoes_hora_extra', ['aprovador_usuario_id', 'status'], unique=False)
    op.create_index('ix_sol_he_status_data', 'solicitacoes_hora_extra', ['status', 'data_programacao'], unique=False)
    op.create_index(op.f('ix_solicitacoes_hora_extra_data_programacao'), 'solicitacoes_hora_extra', ['data_programacao'], unique=False)
    op.create_index(op.f('ix_solicitacoes_hora_extra_nome_unidade'), 'solicitacoes_hora_extra', ['nome_unidade'], unique=False)
    op.create_index(op.f('ix_solicitacoes_hora_extra_programacao_id'), 'solicitacoes_hora_extra', ['programacao_id'], unique=False)
    op.add_column('coordenadores_supervisores', sa.Column('usuario_id', sa.Integer(), nullable=True))
    op.create_index('ix_coord_sup_usuario_id', 'coordenadores_supervisores', ['usuario_id'], unique=False)
    op.create_foreign_key(None, 'coordenadores_supervisores', 'usuarios', ['usuario_id'], ['id'], ondelete='SET NULL')
    op.add_column('remanejamentos_assistenciais', sa.Column('origem_programacao_id', sa.Integer(), nullable=True))
    op.add_column('remanejamentos_assistenciais', sa.Column('justificativa', sa.Text(), nullable=True))
    op.create_index('ix_remanejamento_origem_prog_id', 'remanejamentos_assistenciais', ['origem_programacao_id'], unique=False)
    op.create_foreign_key(None, 'remanejamentos_assistenciais', 'programacoes_assistenciais', ['origem_programacao_id'], ['id'], ondelete='CASCADE')
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    # WARNING: constraint name is None; this directive will fail as
    # rendered.  Add a name, or use a naming convention; see
    # https://alembic.sqlalchemy.org/en/latest/naming.html
    op.drop_constraint(None, 'remanejamentos_assistenciais', type_='foreignkey')
    op.drop_index('ix_remanejamento_origem_prog_id', table_name='remanejamentos_assistenciais')
    op.drop_column('remanejamentos_assistenciais', 'justificativa')
    op.drop_column('remanejamentos_assistenciais', 'origem_programacao_id')
    # WARNING: constraint name is None; this directive will fail as
    # rendered.  Add a name, or use a naming convention; see
    # https://alembic.sqlalchemy.org/en/latest/naming.html
    op.drop_constraint(None, 'coordenadores_supervisores', type_='foreignkey')
    op.drop_index('ix_coord_sup_usuario_id', table_name='coordenadores_supervisores')
    op.drop_column('coordenadores_supervisores', 'usuario_id')
    op.drop_index(op.f('ix_solicitacoes_hora_extra_programacao_id'), table_name='solicitacoes_hora_extra')
    op.drop_index(op.f('ix_solicitacoes_hora_extra_nome_unidade'), table_name='solicitacoes_hora_extra')
    op.drop_index(op.f('ix_solicitacoes_hora_extra_data_programacao'), table_name='solicitacoes_hora_extra')
    op.drop_index('ix_sol_he_status_data', table_name='solicitacoes_hora_extra')
    op.drop_index('ix_sol_he_aprovador_status', table_name='solicitacoes_hora_extra')
    op.drop_table('solicitacoes_hora_extra')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/a00e19148b00_add_senha_hash_usuarios.py`
```python
"""add_senha_hash_usuarios

Revision ID: a00e19148b00
Revises: e974ad4309c8
Create Date: 2026-11-17 15:21:05.482552

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a00e19148b00'
down_revision: Union[str, Sequence[str], None] = 'e974ad4309c8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('usuarios', sa.Column('senha_hash', sa.String(length=255), nullable=True))
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('usuarios', 'senha_hash')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/acb790bb9203_ajuste_em_tabelas.py`
```python
"""Ajuste  em tabelas

Revision ID: acb790bb9203
Revises: c6e5ad53859b
Create Date: 2026-11-25 13:38:12.840021

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'acb790bb9203'
down_revision: Union[str, Sequence[str], None] = 'c6e5ad53859b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('censo_internacao_unidades',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('nome_unidade', sa.String(length=180), nullable=False),
    sa.Column('qtd_internacao', sa.Integer(), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_censo_internacao_atualizado_em', 'censo_internacao_unidades', ['atualizado_em'], unique=False)
    op.create_index(op.f('ix_censo_internacao_unidades_nome_unidade'), 'censo_internacao_unidades', ['nome_unidade'], unique=True)
    op.create_table('programacoes_assistenciais',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('nome_unidade', sa.String(length=180), nullable=False),
    sa.Column('gestor_id', sa.Integer(), nullable=False),
    sa.Column('data_programacao', sa.Date(), nullable=False),
    sa.Column('turno', sa.String(length=15), nullable=False),
    sa.Column('qtd_colaboradores_programados', sa.Integer(), nullable=False),
    sa.Column('leitos_fisicos', sa.Integer(), nullable=False),
    sa.Column('leitos_bloqueados', sa.Integer(), nullable=False),
    sa.Column('qtd_emprestados', sa.Integer(), nullable=False),
    sa.Column('qtd_recebidos', sa.Integer(), nullable=False),
    sa.Column('qtd_colaboradores_efetivos', sa.Integer(), nullable=False),
    sa.Column('pacientes_internados', sa.Integer(), nullable=False),
    sa.Column('leitos_operacionais', sa.Integer(), nullable=False),
    sa.Column('leitos_vagos', sa.Integer(), nullable=False),
    sa.Column('taxa_ocupacao', sa.Numeric(precision=6, scale=2), nullable=False),
    sa.Column('pacientes_por_colaborador', sa.Numeric(precision=6, scale=2), nullable=False),
    sa.Column('leitos_por_colaborador', sa.Numeric(precision=6, scale=2), nullable=False),
    sa.Column('observacao', sa.Text(), nullable=True),
    sa.Column('criado_em', sa.DateTime(timezone=True), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.CheckConstraint("turno IN ('DIURNO', 'NOTURNO')", name='ck_prog_turno'),
    sa.CheckConstraint('leitos_bloqueados >= 0', name='ck_prog_leitos_bloq'),
    sa.CheckConstraint('leitos_fisicos >= 0', name='ck_prog_leitos_fisicos'),
    sa.CheckConstraint('qtd_colaboradores_programados >= 0', name='ck_prog_colab_prog'),
    sa.ForeignKeyConstraint(['gestor_id'], ['usuarios.id'], ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('nome_unidade', 'data_programacao', 'turno', name='uq_prog_assistencial_unidade_data_turno')
    )
    op.create_index('ix_prog_assistencial_data_turno', 'programacoes_assistenciais', ['data_programacao', 'turno'], unique=False)
    op.create_index('ix_prog_assistencial_gestor_id', 'programacoes_assistenciais', ['gestor_id'], unique=False)
    op.create_index(op.f('ix_programacoes_assistenciais_data_programacao'), 'programacoes_assistenciais', ['data_programacao'], unique=False)
    op.create_index(op.f('ix_programacoes_assistenciais_nome_unidade'), 'programacoes_assistenciais', ['nome_unidade'], unique=False)
    op.create_table('remanejamentos_assistenciais',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('programacao_id', sa.Integer(), nullable=False),
    sa.Column('tipo', sa.String(length=20), nullable=False),
    sa.Column('quantidade', sa.Integer(), nullable=False),
    sa.Column('unidade_contraparte', sa.String(length=180), nullable=False),
    sa.CheckConstraint("tipo IN ('EMPRESTIMO', 'RECEBIMENTO')", name='ck_remanejamento_tipo'),
    sa.CheckConstraint('quantidade > 0', name='ck_remanejamento_qtd'),
    sa.ForeignKeyConstraint(['programacao_id'], ['programacoes_assistenciais.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_remanejamento_prog_id', 'remanejamentos_assistenciais', ['programacao_id'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index('ix_remanejamento_prog_id', table_name='remanejamentos_assistenciais')
    op.drop_table('remanejamentos_assistenciais')
    op.drop_index(op.f('ix_programacoes_assistenciais_nome_unidade'), table_name='programacoes_assistenciais')
    op.drop_index(op.f('ix_programacoes_assistenciais_data_programacao'), table_name='programacoes_assistenciais')
    op.drop_index('ix_prog_assistencial_gestor_id', table_name='programacoes_assistenciais')
    op.drop_index('ix_prog_assistencial_data_turno', table_name='programacoes_assistenciais')
    op.drop_table('programacoes_assistenciais')
    op.drop_index(op.f('ix_censo_internacao_unidades_nome_unidade'), table_name='censo_internacao_unidades')
    op.drop_index('ix_censo_internacao_atualizado_em', table_name='censo_internacao_unidades')
    op.drop_table('censo_internacao_unidades')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/b2d52a06db31_colunas_novas.py`
```python
"""Colunas  novas

Revision ID: b2d52a06db31
Revises: 323dd5ffe0b4
Create Date: 2026-11-26 14:55:51.654467

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'b2d52a06db31'
down_revision = '323dd5ffe0b4'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        'programacoes_assistenciais',
        sa.Column('qtd_aux_12h', sa.Integer(), server_default=sa.text('0'), nullable=False),
    )
    op.add_column(
        'programacoes_assistenciais',
        sa.Column('qtd_aux_6h_manha', sa.Integer(), server_default=sa.text('0'), nullable=False),
    )
    op.add_column(
        'programacoes_assistenciais',
        sa.Column('qtd_aux_6h_tarde', sa.Integer(), server_default=sa.text('0'), nullable=False),
    )
    op.add_column(
        'programacoes_assistenciais',
        sa.Column('tem_colaboradores_novos', sa.Boolean(), server_default=sa.text('false'), nullable=False),
    )
    op.add_column(
        'programacoes_assistenciais',
        sa.Column('qtd_colaboradores_novos', sa.Integer(), server_default=sa.text('0'), nullable=False),
    )
    op.add_column(
        'programacoes_assistenciais',
        sa.Column('pacientes_colaboradores_novos', sa.Integer(), server_default=sa.text('0'), nullable=False),
    )
    op.add_column(
        'programacoes_assistenciais',
        sa.Column('detalhe_colaboradores_novos', sa.Text(), nullable=True),
    )


def downgrade() -> None:
    op.drop_column('programacoes_assistenciais', 'detalhe_colaboradores_novos')
    op.drop_column('programacoes_assistenciais', 'pacientes_colaboradores_novos')
    op.drop_column('programacoes_assistenciais', 'qtd_colaboradores_novos')
    op.drop_column('programacoes_assistenciais', 'tem_colaboradores_novos')
    op.drop_column('programacoes_assistenciais', 'qtd_aux_6h_tarde')
    op.drop_column('programacoes_assistenciais', 'qtd_aux_6h_manha')
    op.drop_column('programacoes_assistenciais', 'qtd_aux_12h')
```

### Arquivo: `migrations/versions/c4e3e7aaa635_descricao_da_sua_mudanca.py`
```python
"""descricao_da_sua_mudanca

Revision ID: c4e3e7aaa635
Revises: 0d0af4141574
Create Date: 2026-12-01 08:38:13.512397

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c4e3e7aaa635'
down_revision: Union[str, Sequence[str], None] = '0d0af4141574'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.execute("CREATE EXTENSION IF NOT EXISTS pg_trgm")
    # ... resto da migration (create_index etc.)
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index(op.f('ix_analises_avaliador_id'), table_name='analises_faltas')
    op.drop_index(op.f('ix_analises_cobridor_id'), table_name='analises_faltas')
    op.create_index('ix_analises_avaliador_respondido', 'analises_faltas', ['avaliador_id', 'respondido_em'], unique=False)
    op.create_index('ix_analises_cobridor_ocorrencia', 'analises_faltas', ['cobridor_colaborador_id', 'ocorrencia_id'], unique=False, postgresql_where=sa.text('cobridor_colaborador_id IS NOT NULL'))
    op.create_index('ix_colaboradores_cracha_ativo_partial', 'colaboradores', ['cracha'], unique=False, postgresql_where=sa.text('ativo IS TRUE'))
    op.create_index('ix_colaboradores_cracha_trgm', 'colaboradores', ['cracha'], unique=False, postgresql_using='gin', postgresql_ops={'cracha': 'gin_trgm_ops'})
    op.create_index('ix_colaboradores_nome_trgm', 'colaboradores', ['nome'], unique=False, postgresql_using='gin', postgresql_ops={'nome': 'gin_trgm_ops'})
    op.create_index('ix_conduta_cat_nome_lower', 'condutas_assistenciais_catalogo', [sa.literal_column("lower('nome')")], unique=False)
    op.drop_index(op.f('ix_convites_colaborador_id'), table_name='convites_acesso')
    op.create_index('ix_convites_colaborador_status', 'convites_acesso', ['colaborador_id', 'status'], unique=False)
    op.create_index('ix_convites_disponivel_expira', 'convites_acesso', ['colaborador_id', 'expira_em'], unique=False, postgresql_where=sa.text("status = 'DISPONIVEL'"))
    op.create_index('ix_coord_sup_nome_lower', 'coordenadores_supervisores', [sa.literal_column("lower('nome')")], unique=False)
    op.drop_index(op.f('ix_hist_desfeitas_usuario_id'), table_name='historico_analises_desfeitas')
    op.create_index('ix_hist_desfeitas_cc_desfeito', 'historico_analises_desfeitas', ['centro_custo_id', 'desfeito_em'], unique=False)
    op.create_index('ix_hist_desfeitas_transf_colab', 'historico_analises_desfeitas', ['colaborador_id', 'desfeito_em'], unique=False, postgresql_where=sa.text("motivo LIKE 'Transferência de Centro de Custo%%'"))
    op.create_index('ix_hist_desfeitas_usuario_desfeito', 'historico_analises_desfeitas', ['desfeito_por_id', 'desfeito_em'], unique=False)
    op.create_index('ix_leitos_fisicos_nome_lower', 'leitos_fisicos_unidades', [sa.literal_column("lower('nome_setor')")], unique=False)
    op.create_index('ix_ocorrencias_cc_data', 'ocorrencias_faltas', ['centro_custo_id', 'data_ocorrencia'], unique=False)
    op.drop_index(op.f('ix_prog_assistencial_gestor_id'), table_name='programacoes_assistenciais')
    op.create_index('ix_prog_assistencial_atualizado_em', 'programacoes_assistenciais', ['atualizado_em'], unique=False)
    op.create_index('ix_prog_assistencial_gestor_atualizado', 'programacoes_assistenciais', ['gestor_id', 'atualizado_em'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index('ix_prog_assistencial_gestor_atualizado', table_name='programacoes_assistenciais')
    op.drop_index('ix_prog_assistencial_atualizado_em', table_name='programacoes_assistenciais')
    op.create_index(op.f('ix_prog_assistencial_gestor_id'), 'programacoes_assistenciais', ['gestor_id'], unique=False)
    op.drop_index('ix_ocorrencias_cc_data', table_name='ocorrencias_faltas')
    op.drop_index('ix_leitos_fisicos_nome_lower', table_name='leitos_fisicos_unidades')
    op.drop_index('ix_hist_desfeitas_usuario_desfeito', table_name='historico_analises_desfeitas')
    op.drop_index('ix_hist_desfeitas_transf_colab', table_name='historico_analises_desfeitas', postgresql_where=sa.text("motivo LIKE 'Transferência de Centro de Custo%%'"))
    op.drop_index('ix_hist_desfeitas_cc_desfeito', table_name='historico_analises_desfeitas')
    op.create_index(op.f('ix_hist_desfeitas_usuario_id'), 'historico_analises_desfeitas', ['desfeito_por_id'], unique=False)
    op.drop_index('ix_coord_sup_nome_lower', table_name='coordenadores_supervisores')
    op.drop_index('ix_convites_disponivel_expira', table_name='convites_acesso', postgresql_where=sa.text("status = 'DISPONIVEL'"))
    op.drop_index('ix_convites_colaborador_status', table_name='convites_acesso')
    op.create_index(op.f('ix_convites_colaborador_id'), 'convites_acesso', ['colaborador_id'], unique=False)
    op.drop_index('ix_conduta_cat_nome_lower', table_name='condutas_assistenciais_catalogo')
    op.drop_index('ix_colaboradores_nome_trgm', table_name='colaboradores', postgresql_using='gin', postgresql_ops={'nome': 'gin_trgm_ops'})
    op.drop_index('ix_colaboradores_cracha_trgm', table_name='colaboradores', postgresql_using='gin', postgresql_ops={'cracha': 'gin_trgm_ops'})
    op.drop_index('ix_colaboradores_cracha_ativo_partial', table_name='colaboradores', postgresql_where=sa.text('ativo IS TRUE'))
    op.drop_index('ix_analises_cobridor_ocorrencia', table_name='analises_faltas', postgresql_where=sa.text('cobridor_colaborador_id IS NOT NULL'))
    op.drop_index('ix_analises_avaliador_respondido', table_name='analises_faltas')
    op.create_index(op.f('ix_analises_cobridor_id'), 'analises_faltas', ['cobridor_colaborador_id'], unique=False)
    op.create_index(op.f('ix_analises_avaliador_id'), 'analises_faltas', ['avaliador_id'], unique=False)
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/c68163c9383c_adiciona_turno_cobertura_analise_falta.py`
```python
"""adiciona_turno_cobertura_analise_falta

Revision ID: c68163c9383c
Revises: 71024381f0ae
Create Date: 2026-11-18 15:07:02.549558

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c68163c9383c'
down_revision: Union[str, Sequence[str], None] = '71024381f0ae'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('analises_faltas', sa.Column('turno_cobertura', sa.String(length=30), nullable=True))
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('analises_faltas', 'turno_cobertura')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/c6e5ad53859b_tabelas_da_etapa_1.py`
```python
""" TAbelas  da ETAPA 1

Revision ID: c6e5ad53859b
Revises: 33872a169e5d
Create Date: 2026-11-25 09:24:42.264241

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c6e5ad53859b'
down_revision: Union[str, Sequence[str], None] = '33872a169e5d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('censo_internacao_unidades',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('centro_custo_id', sa.Integer(), nullable=False),
    sa.Column('pacientes_internados', sa.Integer(), nullable=False),
    sa.Column('pacientes_leito_extra', sa.Integer(), nullable=False),
    sa.Column('fonte_arquivo', sa.String(length=255), nullable=True),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['centro_custo_id'], ['centros_custo.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('centro_custo_id')
    )
    op.create_index('ix_censo_internacao_atualizado_em', 'censo_internacao_unidades', ['atualizado_em'], unique=False)
    op.create_table('de_para_unidades_censo',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('unidade_chave_mv', sa.String(length=180), nullable=False),
    sa.Column('unidade_nome_original', sa.String(length=180), nullable=False),
    sa.Column('centro_custo_id', sa.Integer(), nullable=True),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['centro_custo_id'], ['centros_custo.id'], ondelete='SET NULL'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_de_para_censo_cc_id', 'de_para_unidades_censo', ['centro_custo_id'], unique=False)
    op.create_index(op.f('ix_de_para_unidades_censo_unidade_chave_mv'), 'de_para_unidades_censo', ['unidade_chave_mv'], unique=True)
    op.create_table('programacoes_assistenciais',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('centro_custo_id', sa.Integer(), nullable=False),
    sa.Column('gestor_id', sa.Integer(), nullable=False),
    sa.Column('data_programacao', sa.Date(), nullable=False),
    sa.Column('turno', sa.String(length=15), nullable=False),
    sa.Column('qtd_colaboradores_programados', sa.Integer(), nullable=False),
    sa.Column('leitos_fisicos', sa.Integer(), nullable=False),
    sa.Column('leitos_bloqueados', sa.Integer(), nullable=False),
    sa.Column('qtd_emprestados', sa.Integer(), nullable=False),
    sa.Column('qtd_recebidos', sa.Integer(), nullable=False),
    sa.Column('qtd_colaboradores_efetivos', sa.Integer(), nullable=False),
    sa.Column('pacientes_internados', sa.Integer(), nullable=False),
    sa.Column('leitos_operacionais', sa.Integer(), nullable=False),
    sa.Column('leitos_vagos', sa.Integer(), nullable=False),
    sa.Column('taxa_ocupacao', sa.Numeric(precision=6, scale=2), nullable=False),
    sa.Column('pacientes_por_colaborador', sa.Numeric(precision=6, scale=2), nullable=False),
    sa.Column('leitos_por_colaborador', sa.Numeric(precision=6, scale=2), nullable=False),
    sa.Column('observacao', sa.Text(), nullable=True),
    sa.Column('criado_em', sa.DateTime(timezone=True), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.CheckConstraint("turno IN ('DIURNO', 'NOTURNO')", name='ck_prog_turno'),
    sa.CheckConstraint('leitos_bloqueados >= 0', name='ck_prog_leitos_bloq'),
    sa.CheckConstraint('leitos_fisicos >= 0', name='ck_prog_leitos_fisicos'),
    sa.CheckConstraint('qtd_colaboradores_programados >= 0', name='ck_prog_colab_prog'),
    sa.ForeignKeyConstraint(['centro_custo_id'], ['centros_custo.id'], ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['gestor_id'], ['usuarios.id'], ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('centro_custo_id', 'data_programacao', 'turno', name='uq_prog_assistencial_cc_data_turno')
    )
    op.create_index('ix_prog_assistencial_data_turno', 'programacoes_assistenciais', ['data_programacao', 'turno'], unique=False)
    op.create_index('ix_prog_assistencial_gestor_id', 'programacoes_assistenciais', ['gestor_id'], unique=False)
    op.create_index(op.f('ix_programacoes_assistenciais_data_programacao'), 'programacoes_assistenciais', ['data_programacao'], unique=False)
    op.create_table('remanejamentos_assistenciais',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('programacao_id', sa.Integer(), nullable=False),
    sa.Column('tipo', sa.String(length=20), nullable=False),
    sa.Column('quantidade', sa.Integer(), nullable=False),
    sa.Column('centro_custo_contraparte_id', sa.Integer(), nullable=False),
    sa.CheckConstraint("tipo IN ('EMPRESTIMO', 'RECEBIMENTO')", name='ck_remanejamento_tipo'),
    sa.CheckConstraint('quantidade > 0', name='ck_remanejamento_qtd'),
    sa.ForeignKeyConstraint(['centro_custo_contraparte_id'], ['centros_custo.id'], ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['programacao_id'], ['programacoes_assistenciais.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_remanejamento_prog_id', 'remanejamentos_assistenciais', ['programacao_id'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index('ix_remanejamento_prog_id', table_name='remanejamentos_assistenciais')
    op.drop_table('remanejamentos_assistenciais')
    op.drop_index(op.f('ix_programacoes_assistenciais_data_programacao'), table_name='programacoes_assistenciais')
    op.drop_index('ix_prog_assistencial_gestor_id', table_name='programacoes_assistenciais')
    op.drop_index('ix_prog_assistencial_data_turno', table_name='programacoes_assistenciais')
    op.drop_table('programacoes_assistenciais')
    op.drop_index(op.f('ix_de_para_unidades_censo_unidade_chave_mv'), table_name='de_para_unidades_censo')
    op.drop_index('ix_de_para_censo_cc_id', table_name='de_para_unidades_censo')
    op.drop_table('de_para_unidades_censo')
    op.drop_index('ix_censo_internacao_atualizado_em', table_name='censo_internacao_unidades')
    op.drop_table('censo_internacao_unidades')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/e08f6a1599d7_adicionado_colunas_de_conduta.py`
```python
""" Adicionado colunas  de conduta

Revision ID: e08f6a1599d7
Revises: 0b17c4921c72
Create Date: 2026-11-30 15:52:34.404223

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e08f6a1599d7'
down_revision: Union[str, Sequence[str], None] = '0b17c4921c72'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('ocorrencias_condutas_assistenciais',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('nome_unidade', sa.String(length=180), nullable=False),
    sa.Column('data_programacao', sa.Date(), nullable=False),
    sa.Column('turno', sa.String(length=15), nullable=False),
    sa.Column('ocorrencia_ausencia', sa.Boolean(), nullable=False),
    sa.Column('ocorrencia_cancelamento_emprestimo', sa.Boolean(), nullable=False),
    sa.Column('conduta_tipo', sa.String(length=50), nullable=False),
    sa.Column('conduta_label', sa.String(length=120), nullable=False),
    sa.Column('conduta_detalhe', sa.Text(), nullable=True),
    sa.Column('registrado_por_id', sa.Integer(), nullable=False),
    sa.Column('criado_em', sa.DateTime(timezone=True), nullable=False),
    sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
    sa.CheckConstraint("turno IN ('DIURNO', 'NOTURNO')", name='ck_ocorr_conduta_turno'),
    sa.ForeignKeyConstraint(['registrado_por_id'], ['usuarios.id'], ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('nome_unidade', 'data_programacao', 'turno', name='uq_ocorr_conduta_unidade_data_turno')
    )
    op.create_index('ix_ocorr_conduta_data_turno', 'ocorrencias_condutas_assistenciais', ['data_programacao', 'turno'], unique=False)
    op.create_index(op.f('ix_ocorrencias_condutas_assistenciais_data_programacao'), 'ocorrencias_condutas_assistenciais', ['data_programacao'], unique=False)
    op.create_index(op.f('ix_ocorrencias_condutas_assistenciais_nome_unidade'), 'ocorrencias_condutas_assistenciais', ['nome_unidade'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index(op.f('ix_ocorrencias_condutas_assistenciais_nome_unidade'), table_name='ocorrencias_condutas_assistenciais')
    op.drop_index(op.f('ix_ocorrencias_condutas_assistenciais_data_programacao'), table_name='ocorrencias_condutas_assistenciais')
    op.drop_index('ix_ocorr_conduta_data_turno', table_name='ocorrencias_condutas_assistenciais')
    op.drop_table('ocorrencias_condutas_assistenciais')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/e974ad4309c8_criacao_tabelas.py`
```python
"""criacao_tabelas

Revision ID: e974ad4309c8
Revises: 
Create Date: 2026-11-17 12:25:06.940972

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e974ad4309c8'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('cargos',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('codigo_cargo', sa.String(length=30), nullable=False),
    sa.Column('titulo', sa.String(length=120), nullable=False),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('codigo_cargo')
    )
    op.create_table('unidades',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('codigo_unidade', sa.String(length=20), nullable=False),
    sa.Column('nome', sa.String(length=120), nullable=False),
    sa.Column('ativo', sa.Boolean(), nullable=False),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('codigo_unidade')
    )
    op.create_table('centros_custo',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('codigo_cc', sa.String(length=30), nullable=False),
    sa.Column('nome', sa.String(length=150), nullable=False),
    sa.Column('unidade_id', sa.Integer(), nullable=False),
    sa.Column('ativo', sa.Boolean(), nullable=False),
    sa.ForeignKeyConstraint(['unidade_id'], ['unidades.id'], ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_centros_custo_codigo_cc'), 'centros_custo', ['codigo_cc'], unique=True)
    op.create_table('colaboradores',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('cracha', sa.String(length=20), nullable=False),
    sa.Column('nome', sa.String(length=150), nullable=False),
    sa.Column('cpf', sa.String(length=11), nullable=False),
    sa.Column('data_nascimento', sa.Date(), nullable=False),
    sa.Column('email', sa.String(length=150), nullable=True),
    sa.Column('cargo_id', sa.Integer(), nullable=False),
    sa.Column('centro_custo_id', sa.Integer(), nullable=False),
    sa.Column('ativo', sa.Boolean(), nullable=False),
    sa.ForeignKeyConstraint(['cargo_id'], ['cargos.id'], ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['centro_custo_id'], ['centros_custo.id'], ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_colaboradores_cpf'), 'colaboradores', ['cpf'], unique=True)
    op.create_index(op.f('ix_colaboradores_cracha'), 'colaboradores', ['cracha'], unique=True)
    op.create_table('ocorrencias_faltas',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('colaborador_id', sa.Integer(), nullable=False),
    sa.Column('centro_custo_id', sa.Integer(), nullable=False),
    sa.Column('data_ocorrencia', sa.Date(), nullable=False),
    sa.Column('status', sa.String(length=20), nullable=False),
    sa.Column('importado_em', sa.DateTime(timezone=True), nullable=False),
    sa.CheckConstraint("status IN ('PENDENTE', 'ANALISADA')", name='ck_status_ocorrencia'),
    sa.ForeignKeyConstraint(['centro_custo_id'], ['centros_custo.id'], ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['colaborador_id'], ['colaboradores.id'], ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('colaborador_id', 'data_ocorrencia', name='uq_colaborador_data_falta')
    )
    op.create_index('ix_ocorrencias_cc_status', 'ocorrencias_faltas', ['centro_custo_id', 'status'], unique=False)
    op.create_index(op.f('ix_ocorrencias_faltas_data_ocorrencia'), 'ocorrencias_faltas', ['data_ocorrencia'], unique=False)
    op.create_table('usuarios',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('colaborador_id', sa.Integer(), nullable=False),
    sa.Column('role', sa.String(length=20), nullable=False),
    sa.Column('ativo', sa.Boolean(), nullable=False),
    sa.Column('criado_em', sa.DateTime(timezone=True), nullable=False),
    sa.CheckConstraint("role IN ('ROOT', 'GESTOR')", name='ck_role_usuario'),
    sa.ForeignKeyConstraint(['colaborador_id'], ['colaboradores.id'], ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('colaborador_id')
    )
    op.create_table('analises_faltas',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('ocorrencia_id', sa.Integer(), nullable=False),
    sa.Column('avaliador_id', sa.Integer(), nullable=False),
    sa.Column('comunicada_2h_antecedencia', sa.Boolean(), nullable=False),
    sa.Column('foi_troca_folga', sa.Boolean(), nullable=False),
    sa.Column('autorizado_hora_extra', sa.Boolean(), nullable=False),
    sa.Column('conseguiu_he_cobertura', sa.Boolean(), nullable=False),
    sa.Column('redividiu_equipe', sa.Boolean(), nullable=False),
    sa.Column('respondido_em', sa.DateTime(timezone=True), nullable=False),
    sa.CheckConstraint('NOT (autorizado_hora_extra = FALSE AND conseguiu_he_cobertura = TRUE)', name='ck_consistencia_hora_extra_cobertura'),
    sa.ForeignKeyConstraint(['avaliador_id'], ['usuarios.id'], ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['ocorrencia_id'], ['ocorrencias_faltas.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('ocorrencia_id')
    )
    op.create_table('convites_acesso',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('codigo_hash', sa.String(length=64), nullable=False),
    sa.Column('colaborador_id', sa.Integer(), nullable=False),
    sa.Column('email_destino', sa.String(length=150), nullable=False),
    sa.Column('status', sa.String(length=20), nullable=False),
    sa.Column('expira_em', sa.DateTime(timezone=True), nullable=False),
    sa.Column('criado_por_id', sa.Integer(), nullable=False),
    sa.Column('criado_em', sa.DateTime(timezone=True), nullable=False),
    sa.Column('utilizado_em', sa.DateTime(timezone=True), nullable=True),
    sa.CheckConstraint("status IN ('DISPONIVEL', 'UTILIZADO', 'EXPIRADO', 'CANCELADO')", name='ck_status_convite'),
    sa.ForeignKeyConstraint(['colaborador_id'], ['colaboradores.id'], ondelete='RESTRICT'),
    sa.ForeignKeyConstraint(['criado_por_id'], ['usuarios.id'], ondelete='RESTRICT'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_convites_acesso_codigo_hash'), 'convites_acesso', ['codigo_hash'], unique=True)
    op.create_index(op.f('ix_convites_acesso_status'), 'convites_acesso', ['status'], unique=False)
    op.create_table('usuario_centros_custo',
    sa.Column('usuario_id', sa.Integer(), nullable=False),
    sa.Column('centro_custo_id', sa.Integer(), nullable=False),
    sa.ForeignKeyConstraint(['centro_custo_id'], ['centros_custo.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['usuario_id'], ['usuarios.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('usuario_id', 'centro_custo_id')
    )
    op.create_table('convite_centros_custo',
    sa.Column('convite_id', sa.Integer(), nullable=False),
    sa.Column('centro_custo_id', sa.Integer(), nullable=False),
    sa.ForeignKeyConstraint(['centro_custo_id'], ['centros_custo.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['convite_id'], ['convites_acesso.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('convite_id', 'centro_custo_id')
    )
    op.create_table('logs_envio_email',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('convite_id', sa.Integer(), nullable=False),
    sa.Column('destinatario', sa.String(length=150), nullable=False),
    sa.Column('status_envio', sa.String(length=20), nullable=False),
    sa.Column('detalhe_erro', sa.Text(), nullable=True),
    sa.Column('tentativa_em', sa.DateTime(timezone=True), nullable=False),
    sa.CheckConstraint("status_envio IN ('ENVIADO', 'ERRO')", name='ck_status_log_email'),
    sa.ForeignKeyConstraint(['convite_id'], ['convites_acesso.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_table('logs_envio_email')
    op.drop_table('convite_centros_custo')
    op.drop_table('usuario_centros_custo')
    op.drop_index(op.f('ix_convites_acesso_status'), table_name='convites_acesso')
    op.drop_index(op.f('ix_convites_acesso_codigo_hash'), table_name='convites_acesso')
    op.drop_table('convites_acesso')
    op.drop_table('analises_faltas')
    op.drop_table('usuarios')
    op.drop_index(op.f('ix_ocorrencias_faltas_data_ocorrencia'), table_name='ocorrencias_faltas')
    op.drop_index('ix_ocorrencias_cc_status', table_name='ocorrencias_faltas')
    op.drop_table('ocorrencias_faltas')
    op.drop_index(op.f('ix_colaboradores_cracha'), table_name='colaboradores')
    op.drop_index(op.f('ix_colaboradores_cpf'), table_name='colaboradores')
    op.drop_table('colaboradores')
    op.drop_index(op.f('ix_centros_custo_codigo_cc'), table_name='centros_custo')
    op.drop_table('centros_custo')
    op.drop_table('unidades')
    op.drop_table('cargos')
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/f3050fd6d76a_otimizacao_indices_performance.py`
```python
"""otimizacao_indices_performance

Revision ID: f3050fd6d76a
Revises: 4be20ac9860f
Create Date: 2026-11-17 16:30:55.018833

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f3050fd6d76a'
down_revision: Union[str, Sequence[str], None] = '4be20ac9860f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    pass
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    pass
    # ### end Alembic commands ###
```

### Arquivo: `migrations/versions/fc23e2db44ee_tabela_historico_de_analise.py`
```python
""" Tabela historico de analise

Revision ID: fc23e2db44ee
Revises: 521b26f418fa
Create Date: 2026-11-19 13:51:39.397346

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'fc23e2db44ee'
down_revision: Union[str, Sequence[str], None] = '521b26f418fa'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('historico_analises_desfeitas',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('ocorrencia_id', sa.Integer(), nullable=False),
    sa.Column('colaborador_id', sa.Integer(), nullable=False),
    sa.Column('centro_custo_id', sa.Integer(), nullable=False),
    sa.Column('data_ocorrencia', sa.Date(), nullable=False),
    sa.Column('desfeito_por_id', sa.Integer(), nullable=False),
    sa.Column('motivo', sa.Text(), nullable=False),
    sa.Column('dados_analise_anterior', sa.Text(), nullable=True),
    sa.Column('desfeito_em', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['centro_custo_id'], ['centros_custo.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['colaborador_id'], ['colaboradores.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['desfeito_por_id'], ['usuarios.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['ocorrencia_id'], ['ocorrencias_faltas.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_hist_desfeitas_ocorrencia_id', 'historico_analises_desfeitas', ['ocorrencia_id'], unique=False)
    op.create_index('ix_hist_desfeitas_usuario_id', 'historico_analises_desfeitas', ['desfeito_por_id'], unique=False)
    # ### end Alembic commands ###


def downgrade() -> None:
    """Downgrade schema."""
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_index('ix_hist_desfeitas_usuario_id', table_name='historico_analises_desfeitas')
    op.drop_index('ix_hist_desfeitas_ocorrencia_id', table_name='historico_analises_desfeitas')
    op.drop_table('historico_analises_desfeitas')
    # ### end Alembic commands ###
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
