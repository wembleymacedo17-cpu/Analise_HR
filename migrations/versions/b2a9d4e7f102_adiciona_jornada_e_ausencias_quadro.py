"""adiciona jornada e ausencias quadro efetivo

Revision ID: b2a9d4e7f102
Revises: fc39c170d7eb
Create Date: 2026-12-30 13:15:00.000000

"""
from typing import Sequence, Union

from alembic import op


revision: str = 'b2a9d4e7f102'
down_revision: Union[str, Sequence[str], None] = 'fc39c170d7eb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        ALTER TABLE programacoes_assistenciais
        ADD COLUMN IF NOT EXISTS qtd_ausencias INTEGER NOT NULL DEFAULT 0
    """)
    op.execute("""
        ALTER TABLE programacoes_assistenciais
        ADD COLUMN IF NOT EXISTS qtd_he_incorporadas INTEGER NOT NULL DEFAULT 0
    """)
    op.execute("""
        ALTER TABLE remanejamentos_assistenciais
        ADD COLUMN IF NOT EXISTS jornada VARCHAR(20) NOT NULL DEFAULT '12H'
    """)
    op.execute("""
        ALTER TABLE ocorrencias_condutas_assistenciais
        ADD COLUMN IF NOT EXISTS jornada VARCHAR(20) NOT NULL DEFAULT '12H'
    """)


def downgrade() -> None:
    op.drop_column('ocorrencias_condutas_assistenciais', 'jornada')
    op.drop_column('remanejamentos_assistenciais', 'jornada')
    op.drop_column('programacoes_assistenciais', 'qtd_he_incorporadas')
    op.drop_column('programacoes_assistenciais', 'qtd_ausencias')