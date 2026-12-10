"""add is_archived to user

Revision ID: 1267ad312f15
Revises: fe56fa70289e
Create Date: 2026-12-08 13:45:25.346866

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '1267ad312f15'
down_revision = 'fe56fa70289e'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        'item',
        sa.Column('is_archived', sa.Boolean(), nullable=False, server_default=sa.false()),
    )


def downgrade():
    op.drop_column('item', 'is_archived')
