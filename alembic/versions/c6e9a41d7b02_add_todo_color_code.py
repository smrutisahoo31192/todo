"""add color code to todos

Revision ID: c6e9a41d7b02
Revises: 154662f78598
Create Date: 2026-11-30 07:10:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = 'c6e9a41d7b02'
down_revision: Union[str, Sequence[str], None] = '154662f78598'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table('todos') as batch_op:
        batch_op.add_column(
            sa.Column(
                'color_code',
                sa.String(length=7),
                nullable=False,
                server_default='#3b82f6',
            )
        )


def downgrade() -> None:
    with op.batch_alter_table('todos') as batch_op:
        batch_op.drop_column('color_code')
