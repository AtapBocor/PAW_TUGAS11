from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    # Bagian 2 poin 2: cetak mata kuliah ber-SKS 3 urut nama
    semua = db.scalars(
        select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    ).all()
    for m in semua:
        print(m.kode, "-", m.nama, f"({m.sks} SKS)")
