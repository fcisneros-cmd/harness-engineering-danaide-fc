"""Tabla tickets (MDA-1)"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "tickets",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("cliente_nombre", sa.Text(), nullable=False),
        sa.Column("cliente_email", sa.Text(), nullable=False),
        sa.Column("categoria", sa.Text(), nullable=False),
        sa.Column("prioridad", sa.Text(), nullable=False),
        sa.Column("descripcion", sa.String(2000), nullable=False),
        sa.Column("estado", sa.Text(), nullable=False),
        sa.Column("nivel", sa.Integer(), nullable=False),
        sa.Column("creado_en", sa.DateTime(timezone=True), nullable=False),
    )


def downgrade():
    op.drop_table("tickets")
