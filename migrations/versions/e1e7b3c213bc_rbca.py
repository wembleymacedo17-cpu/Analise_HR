"""RBCA

Revision ID: e1e7b3c213bc
Revises: 468da2a297b8
Create Date: 2026-12-09 14:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e1e7b3c213bc'
down_revision: Union[str, Sequence[str], None] = '468da2a297b8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'perfis_acesso',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('codigo', sa.String(length=60), nullable=False),
        sa.Column('nome', sa.String(length=100), nullable=False),
        sa.Column('descricao', sa.String(length=255), nullable=True),
        sa.Column('escopo_global', sa.Boolean(), server_default=sa.text('false'), nullable=False),
        sa.Column('is_superadmin', sa.Boolean(), server_default=sa.text('false'), nullable=False),
        sa.Column('is_sistema', sa.Boolean(), server_default=sa.text('false'), nullable=False),
        sa.Column('ativo', sa.Boolean(), server_default=sa.text('true'), nullable=False),
        sa.Column('criado_em', sa.DateTime(timezone=True), nullable=False),
        sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('codigo'),
        sa.UniqueConstraint('nome'),
    )
    op.create_index('ix_perfis_acesso_ativo_nome', 'perfis_acesso', ['ativo', 'nome'], unique=False)
    op.create_index(op.f('ix_perfis_acesso_codigo'), 'perfis_acesso', ['codigo'], unique=True)

    op.create_table(
        'perfil_permissoes',
        sa.Column('perfil_id', sa.Integer(), nullable=False),
        sa.Column('permissao_codigo', sa.String(length=60), nullable=False),
        sa.ForeignKeyConstraint(['perfil_id'], ['perfis_acesso.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('perfil_id', 'permissao_codigo'),
    )

    op.add_column('usuarios', sa.Column('perfil_id', sa.Integer(), nullable=True))
    op.create_index(op.f('ix_usuarios_perfil_id'), 'usuarios', ['perfil_id'], unique=False)
    op.create_foreign_key(
        'fk_usuarios_perfil_id',
        'usuarios',
        'perfis_acesso',
        ['perfil_id'],
        ['id'],
        ondelete='SET NULL',
    )

    op.add_column('convites_acesso', sa.Column('perfil_id', sa.Integer(), nullable=True))
    op.create_foreign_key(
        'fk_convites_acesso_perfil_id',
        'convites_acesso',
        'perfis_acesso',
        ['perfil_id'],
        ['id'],
        ondelete='SET NULL',
    )


def downgrade() -> None:
    op.drop_constraint('fk_convites_acesso_perfil_id', 'convites_acesso', type_='foreignkey')
    op.drop_column('convites_acesso', 'perfil_id')

    op.drop_constraint('fk_usuarios_perfil_id', 'usuarios', type_='foreignkey')
    op.drop_index(op.f('ix_usuarios_perfil_id'), table_name='usuarios')
    op.drop_column('usuarios', 'perfil_id')

    op.drop_table('perfil_permissoes')
    op.drop_index(op.f('ix_perfis_acesso_codigo'), table_name='perfis_acesso')
    op.drop_index('ix_perfis_acesso_ativo_nome', table_name='perfis_acesso')
    op.drop_table('perfis_acesso')
