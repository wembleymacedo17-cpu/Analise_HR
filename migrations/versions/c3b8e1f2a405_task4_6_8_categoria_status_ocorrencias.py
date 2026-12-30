"""task 4 6 8 categoria profissional status cancelamento e novas ocorrencias

Revision ID: c3b8e1f2a405
Revises: b2a9d4e7f102
Create Date: 2026-12-30 14:00:00.000000

"""
from typing import Sequence, Union

from alembic import op


revision: str = 'c3b8e1f2a405'
down_revision: Union[str, Sequence[str], None] = 'b2a9d4e7f102'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        ALTER TABLE remanejamentos_assistenciais
        ADD COLUMN IF NOT EXISTS categoria_profissional VARCHAR(20) NOT NULL DEFAULT 'TEC_AUX'
    """)
    op.execute("""
        ALTER TABLE remanejamentos_assistenciais
        ADD COLUMN IF NOT EXISTS status VARCHAR(20) NOT NULL DEFAULT 'ATIVO'
    """)
    op.execute("""
        ALTER TABLE remanejamentos_assistenciais
        ADD COLUMN IF NOT EXISTS cancelado_em TIMESTAMPTZ NULL
    """)
    op.execute("""
        ALTER TABLE remanejamentos_assistenciais
        ADD COLUMN IF NOT EXISTS cancelado_por_id INTEGER NULL
    """)
    op.execute("""
        ALTER TABLE ocorrencias_condutas_assistenciais
        ADD COLUMN IF NOT EXISTS categoria_profissional VARCHAR(20) NOT NULL DEFAULT 'TEC_AUX'
    """)
    op.execute("""
        ALTER TABLE ocorrencias_condutas_assistenciais
        ADD COLUMN IF NOT EXISTS ocorrencia_cancelamento_he_pre BOOLEAN NOT NULL DEFAULT FALSE
    """)
    op.execute("""
        ALTER TABLE ocorrencias_condutas_assistenciais
        ADD COLUMN IF NOT EXISTS ocorrencia_autorizado_rh BOOLEAN NOT NULL DEFAULT FALSE
    """)


def downgrade() -> None:
    op.drop_column('ocorrencias_condutas_assistenciais', 'ocorrencia_autorizado_rh')
    op.drop_column('ocorrencias_condutas_assistenciais', 'ocorrencia_cancelamento_he_pre')
    op.drop_column('ocorrencias_condutas_assistenciais', 'categoria_profissional')
    op.drop_column('remanejamentos_assistenciais', 'cancelado_por_id')
    op.drop_column('remanejamentos_assistenciais', 'cancelado_em')
    op.drop_column('remanejamentos_assistenciais', 'status')
    op.drop_column('remanejamentos_assistenciais', 'categoria_profissional')