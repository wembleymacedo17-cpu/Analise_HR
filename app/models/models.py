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
    qtd_ausencias = Column(Integer, default=0, nullable=False)
    qtd_emprestados = Column(Integer, default=0, nullable=False)
    qtd_recebidos = Column(Integer, default=0, nullable=False)
    qtd_he_incorporadas = Column(Integer, default=0, nullable=False)
    qtd_colaboradores_efetivos = Column(Integer, nullable=False)
    qtd_aux_12h = Column(Integer, default=0, nullable=False)
    qtd_aux_6h_manha = Column(Integer, default=0, nullable=False)
    qtd_aux_6h_tarde = Column(Integer, default=0, nullable=False)
    tem_colaboradores_novos = Column(Boolean, default=False, nullable=False)
    qtd_colaboradores_novos = Column(Integer, default=0, nullable=False)
    pacientes_colaboradores_novos = Column(Integer, default=0, nullable=False)
    detalhe_colaboradores_novos = Column(Text, nullable=True)
    tem_enfermeiros_novos = Column(Boolean, default=False, nullable=False)
    qtd_enfermeiros_novos = Column(Integer, default=0, nullable=False)
    detalhe_enfermeiros_novos = Column(Text, nullable=True)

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
    jornada = Column(String(20), default="12H", server_default="12H", nullable=False)
    categoria_profissional = Column(String(20), default="TEC_AUX", server_default="TEC_AUX", nullable=False)
    status = Column(String(20), default="ATIVO", server_default="ATIVO", nullable=False)
    cancelado_em = Column(DateTime(timezone=True), nullable=True)
    cancelado_por_id = Column(Integer, ForeignKey("usuarios.id", ondelete="SET NULL"), nullable=True)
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
    categoria_profissional = Column(String(20), default="TEC_AUX", server_default="TEC_AUX", nullable=False)
    jornada = Column(String(20), default="12H", server_default="12H", nullable=False)
    relato_assistencial = Column(Text, nullable=True)

    ocorrencia_ausencia = Column(Boolean, default=False, nullable=False)
    ocorrencia_cancelamento_emprestimo = Column(Boolean, default=False, nullable=False)
    ocorrencia_cancelamento_he_pre = Column(Boolean, default=False, server_default=text("false"), nullable=False)
    ocorrencia_autorizado_rh = Column(Boolean, default=False, server_default=text("false"), nullable=False)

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


class MuralMensagem(Base):
    __tablename__ = 'mural_mensagens'

    id = Column(Integer, primary_key=True, autoincrement=True)
    tipo = Column(String(40), nullable=False, default='AVISO_PERFIL')
    titulo = Column(String(180), nullable=False)
    conteudo = Column(Text, nullable=False)

    alerta_global = Column(Boolean, nullable=False, default=False, server_default=text('false'), index=True)
    severidade = Column(String(20), nullable=False, default='INFO', server_default='INFO')
    tipo_midia = Column(String(20), nullable=True)
    midia_url = Column(Text, nullable=True)

    autor_usuario_id = Column(Integer, ForeignKey('usuarios.id'), nullable=True)
    perfil_destino_id = Column(Integer, ForeignKey('perfis_acesso.id'), nullable=True)

    unidade_origem = Column(String(160), nullable=True)
    unidade_destino = Column(String(160), nullable=True)
    data_referencia = Column(Date, nullable=True)
    turno = Column(String(30), nullable=True)

    payload_acao_json = Column(Text, nullable=True)
    status_acao = Column(String(30), nullable=False, default='PENDENTE')
    aplicada_por_id = Column(Integer, ForeignKey('usuarios.id'), nullable=True)
    aplicada_em = Column(DateTime, nullable=True)
    criado_em = Column(DateTime, nullable=False, default=datetime.utcnow)

    autor = relationship('Usuario', foreign_keys=[autor_usuario_id])
    perfil_destino = relationship('PerfilAcesso', foreign_keys=[perfil_destino_id])
    aplicada_por = relationship('Usuario', foreign_keys=[aplicada_por_id])
    leituras = relationship('MuralMensagemLeitura', back_populates='mensagem', cascade='all, delete-orphan')
    comentarios = relationship('MuralMensagemComentario', back_populates='mensagem', cascade='all, delete-orphan')


class MuralMensagemLeitura(Base):
    __tablename__ = 'mural_mensagens_leituras'
    __table_args__ = (
        UniqueConstraint('mensagem_id', 'usuario_id', name='uq_mural_leitura_msg_usuario'),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    mensagem_id = Column(Integer, ForeignKey('mural_mensagens.id', ondelete='CASCADE'), nullable=False)
    usuario_id = Column(Integer, ForeignKey('usuarios.id', ondelete='CASCADE'), nullable=False)
    lida_em = Column(DateTime, nullable=False, default=datetime.utcnow)

    mensagem = relationship('MuralMensagem', back_populates='leituras')
    usuario = relationship('Usuario')


class MuralMensagemComentario(Base):
    __tablename__ = 'mural_mensagens_comentarios'

    id = Column(Integer, primary_key=True, autoincrement=True)
    mensagem_id = Column(Integer, ForeignKey('mural_mensagens.id', ondelete='CASCADE'), nullable=False)
    usuario_id = Column(Integer, ForeignKey('usuarios.id', ondelete='CASCADE'), nullable=False)
    texto = Column(Text, nullable=False)
    criado_em = Column(DateTime, nullable=False, default=datetime.utcnow)

    mensagem = relationship('MuralMensagem', back_populates='comentarios')
    usuario = relationship('Usuario')

class MuralMensagemReacao(Base):
    __tablename__ = 'mural_mensagens_reacoes'

    id = Column(Integer, primary_key=True, autoincrement=True)
    mensagem_id = Column(Integer, ForeignKey('mural_mensagens.id', ondelete='CASCADE'), nullable=False, index=True)
    usuario_id = Column(Integer, ForeignKey('usuarios.id', ondelete='CASCADE'), nullable=False, index=True)
    tipo = Column(String(20), nullable=False, default='CURTIR')
    criado_em = Column(DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))

    __table_args__ = (
        UniqueConstraint('mensagem_id', 'usuario_id', 'tipo', name='uq_mural_reacao_msg_user_tipo'),
    )


class ChatMensagem(Base):
    __tablename__ = 'chat_mensagens'

    id = Column(Integer, primary_key=True, autoincrement=True)
    remetente_id = Column(Integer, ForeignKey('usuarios.id', ondelete='CASCADE'), nullable=False, index=True)
    destinatario_id = Column(Integer, ForeignKey('usuarios.id', ondelete='CASCADE'), nullable=False, index=True)
    texto = Column(Text, nullable=False)
    lida = Column(Boolean, nullable=False, default=False, index=True)
    criado_em = Column(DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc), index=True)

    remetente = relationship('Usuario', foreign_keys=[remetente_id])
    destinatario = relationship('Usuario', foreign_keys=[destinatario_id])

