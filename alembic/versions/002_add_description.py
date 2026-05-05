"""add description to products

Revision ID: 002
Revises: 001
Create Date: 2025-01-01 00:01:00.000000

Task 9.1, steps 6–8:
  Adds a NOT NULL 'description' column to 'products'.
  Existing rows receive an empty string via server_default so the NOT NULL
  constraint is satisfied without manual data patching.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "002"
down_revision: Union[str, None] = "001"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # batch_alter_table is required for SQLite ALTER TABLE support
    with op.batch_alter_table("products") as batch_op:
        batch_op.add_column(
            sa.Column(
                "description",
                sa.String(500),
                nullable=False,
                server_default="",  # fills existing rows so NOT NULL is satisfied
            )
        )


def downgrade() -> None:
    with op.batch_alter_table("products") as batch_op:
        batch_op.drop_column("description")
