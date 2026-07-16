"""Rename user role enum values

Revision ID: df57e7a1a311
Revises: bab04405e635
Create Date: 2026-07-13

"""

from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "df57e7a1a311"
down_revision: Union[str, Sequence[str], None] = "bab04405e635"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute(
        """
        ALTER TYPE userrole RENAME VALUE 'RESTAURANT' TO 'RESTAURANT_OWNER';
        """
    )

    op.execute(
        """
        ALTER TYPE userrole RENAME VALUE 'DELIVERY' TO 'DELIVERY_PARTNER';
        """
    )


def downgrade() -> None:
    op.execute(
        """
        ALTER TYPE userrole RENAME VALUE 'RESTAURANT_OWNER' TO 'RESTAURANT';
        """
    )

    op.execute(
        """
        ALTER TYPE userrole RENAME VALUE 'DELIVERY_PARTNER' TO 'DELIVERY';
        """
    )