from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

# Bagian 2 poin 4 (percobaan): db.commit() dihapus -> db.refresh(baru) gagal
# (InvalidRequestError: instance bukan persistent), sesi ditutup (rollback),
# dan baris percobaan IF25-21040 tidak tersimpan (cek psql: 0 baris).
with Session(engine) as db:
    # Bagian 2 poin 3: tambahkan satu mata kuliah (hanya bila belum ada,
    # supaya skrip aman dijalankan dua kali)
    sudah_ada = db.scalars(
        select(Matkul).where(Matkul.kode == "IF25-21030")
    ).first()
    if sudah_ada is None:
        baru = Matkul(kode="IF25-21030", nama="Kecerdasan Buatan", sks=3)
        db.add(baru)
        db.commit()  # simpan permanen ke PostgreSQL
        db.refresh(baru)  # isi id baru

    # Bagian 2 poin 2: cetak mata kuliah ber-SKS 3 urut nama
    semua = db.scalars(
        select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    ).all()
    for m in semua:
        print(m.kode, "-", m.nama, f"({m.sks} SKS)")
