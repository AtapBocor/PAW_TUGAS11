"""tambah kolom deskripsi

Revision ID: 13731e7a370b
Revises: 70581c8ea011
Create Date: 2026-12-09 19:17:14.246557

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '13731e7a370b'
down_revision: Union[str, Sequence[str], None] = '70581c8ea011'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Hanya penambahan kolom deskripsi. Operasi drop_table('krs') dan
    # drop_table('mahasiswa') hasil autogenerate dihapus setelah dibaca:
    # kedua tabel itu ada di basis data dari schema.sql (Bagian 1),
    # hanya belum dimodelkan sebagai class di sini.
    op.add_column('matkul', sa.Column('deskripsi', sa.Text(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('matkul', 'deskripsi')
