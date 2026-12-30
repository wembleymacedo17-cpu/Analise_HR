from typing import Sequence, Union

from alembic import op


revision: str = "d4e9f2a1b607"
down_revision: Union[str, Sequence[str], None] = "c3b8e1f2a405"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute(
        "ALTER TABLE solicitacoes_hora_extra DROP CONSTRAINT IF EXISTS ck_sol_he_status;"
    )
    op.execute(
        """
        ALTER TABLE solicitacoes_hora_extra
        ADD CONSTRAINT ck_sol_he_status
        CHECK (status IN ('PENDENTE', 'APROVADA', 'RECUSADA', 'CANCELADA'));
        """
    )


def downgrade() -> None:
    op.execute(
        "ALTER TABLE solicitacoes_hora_extra DROP CONSTRAINT IF EXISTS ck_sol_he_status;"
    )
    op.execute(
        """
        ALTER TABLE solicitacoes_hora_extra
        ADD CONSTRAINT ck_sol_he_status
        CHECK (status IN ('PENDENTE', 'APROVADA', 'RECUSADA'));
        """
    )