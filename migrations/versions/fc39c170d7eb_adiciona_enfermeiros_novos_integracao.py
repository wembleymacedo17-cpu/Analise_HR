"""adiciona enfermeiros novos integracao

Revision ID: fc39c170d7eb
Revises: e1e7b3c213bc
Create Date: 2026-12-30 12:50:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = 'fc39c170d7eb'
down_revision: Union[str, Sequence[str], None] = 'e1e7b3c213bc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        ALTER TABLE programacoes_assistenciais
        ADD COLUMN IF NOT EXISTS tem_enfermeiros_novos BOOLEAN NOT NULL DEFAULT FALSE
    """)
    op.execute("""
        ALTER TABLE programacoes_assistenciais
        ADD COLUMN IF NOT EXISTS qtd_enfermeiros_novos INTEGER NOT NULL DEFAULT 0
    """)
    op.execute("""
        ALTER TABLE programacoes_assistenciais
        ADD COLUMN IF NOT EXISTS detalhe_enfermeiros_novos TEXT NULL
    """)


def downgrade() -> None:
    op.drop_column('programacoes_assistenciais', 'detalhe_enfermeiros_novos')
    op.drop_column('programacoes_assistenciais', 'qtd_enfermeiros_novos')
    op.drop_column('programacoes_assistenciais', 'tem_enfermeiros_novos')