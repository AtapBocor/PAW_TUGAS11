"""tabel matkul

Revision ID: 70581c8ea011
Revises: 
Create Date: 2026-12-09 19:15:53.010366

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '70581c8ea011'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Migrasi baseline: tabel matkul sudah dibuat oleh schema.sql (Bagian 1)
    # dan cocok dengan model Matkul, jadi tidak ada perubahan skema.
    # Operasi drop_table('krs')/('mahasiswa') hasil autogenerate dihapus
    # setelah dibaca: kedua tabel itu ada di basis data dari schema.sql,
    # hanya belum dimodelkan sebagai class di sini.
    pass


def downgrade() -> None:
    """Downgrade schema."""
    # Baseline tanpa perubahan skema, tidak ada yang perlu dibatalkan.
    pass
