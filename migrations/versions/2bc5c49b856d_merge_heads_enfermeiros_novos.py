"""merge heads enfermeiros novos

Revision ID: 2bc5c49b856d
Revises: 041b8654f9e0, fc39c170d7eb
Create Date: 2026-12-30 13:01:03.629290

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2bc5c49b856d'
down_revision: Union[str, Sequence[str], None] = ('041b8654f9e0', 'fc39c170d7eb')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
