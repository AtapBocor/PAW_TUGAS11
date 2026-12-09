from sqlalchemy import CheckConstraint, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Matkul(Base):
    __tablename__ = "matkul"
    __table_args__ = (
        CheckConstraint("sks BETWEEN 1 AND 6", name="matkul_sks_check"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True)
    nama: Mapped[str] = mapped_column(Text)
    sks: Mapped[int]
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)
