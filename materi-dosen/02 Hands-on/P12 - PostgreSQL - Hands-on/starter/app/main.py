from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import get_db
from .models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


class MatkulOut(MatkulIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


DB = Annotated[Session, Depends(get_db)]


# Bagian 3 poin 4 dibuktikan dengan restart: POST IF25-21055 (Sistem Operasi)
# tetap muncul di GET /matkul setelah server dimatikan dan dinyalakan lagi,
# karena data tersimpan di PostgreSQL (bukan list Python di memori).
@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(db: DB, sks: int | None = None, batas: int = 10):
    q = select(Matkul)
    if sks is not None:
        q = q.where(Matkul.sks == sks)
    q = q.order_by(Matkul.id).limit(batas)
    return db.scalars(q).all()


@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(m: MatkulIn, db: DB):
    sudah_ada = db.scalars(
        select(Matkul).where(Matkul.kode == m.kode)
    ).first()
    if sudah_ada is not None:
        raise HTTPException(
            status_code=409, detail=f"Kode {m.kode} sudah ada"
        )
    baru = Matkul(**m.model_dump())
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return baru


@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, m: MatkulIn, db: DB):
    matkul = db.scalars(select(Matkul).where(Matkul.kode == kode)).first()
    if matkul is None:
        raise HTTPException(
            status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan"
        )
    for field, value in m.model_dump().items():
        setattr(matkul, field, value)
    db.commit()
    db.refresh(matkul)
    return matkul


@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str, db: DB):
    matkul = db.scalars(select(Matkul).where(Matkul.kode == kode)).first()
    if matkul is None:
        raise HTTPException(
            status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan"
        )
    db.delete(matkul)
    db.commit()
    return Response(status_code=204)
