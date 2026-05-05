"""create products table

Revision ID: 001
Revises:
Create Date: 2025-01-01 00:00:00.000000

Task 9.1, steps 1–5:
  Creates the 'products' table with id, title, price, count.
  Inserts two initial records to demonstrate the table is working.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "products",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(200), nullable=False),
        sa.Column("price", sa.Float(), nullable=False),
        sa.Column("count", sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_products_id"), "products", ["id"], unique=False)

    # Step 5: add two records after the initial migration
    op.execute("INSERT INTO products (title, price, count) VALUES ('Laptop', 999.99, 10)")
    op.execute("INSERT INTO products (title, price, count) VALUES ('Mouse', 29.99, 50)")


def downgrade() -> None:
    op.drop_index(op.f("ix_products_id"), table_name="products")
    op.drop_table("products")
