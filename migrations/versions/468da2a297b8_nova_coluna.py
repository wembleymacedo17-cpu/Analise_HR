"""Nova coluna

Revision ID: 468da2a297b8
Revises: 00f4c8b5c0dd
Create Date: 2026-12-09 11:38:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '468da2a297b8'
down_revision: Union[str, Sequence[str], None] = '00f4c8b5c0dd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        ALTER TABLE censo_internacao_unidades
        ADD COLUMN IF NOT EXISTS qtd_altas INTEGER NOT NULL DEFAULT 0
    """)
    op.execute("""
        ALTER TABLE censo_internacao_unidades
        ADD COLUMN IF NOT EXISTS qtd_leitos_cedidos INTEGER NOT NULL DEFAULT 0
    """)
    op.execute("""
        ALTER TABLE censo_internacao_unidades
        ADD COLUMN IF NOT EXISTS qtd_leitos_regulados INTEGER NOT NULL DEFAULT 0
    """)
    op.execute("""
        ALTER TABLE ocorrencias_condutas_assistenciais
        ADD COLUMN IF NOT EXISTS categoria_ocorrencia VARCHAR(20) NOT NULL DEFAULT 'ADMINISTRATIVA'
    """)
    op.execute("""
        ALTER TABLE ocorrencias_condutas_assistenciais
        ADD COLUMN IF NOT EXISTS relato_assistencial TEXT NULL
    """)
    op.execute("""
        ALTER TABLE ocorrencias_condutas_assistenciais
        DROP CONSTRAINT IF EXISTS uq_ocorr_conduta_unidade_data_turno
    """)


def downgrade() -> None:
    op.drop_column('censo_internacao_unidades', 'qtd_leitos_regulados')
    op.drop_column('censo_internacao_unidades', 'qtd_leitos_cedidos')
    op.drop_column('censo_internacao_unidades', 'qtd_altas')