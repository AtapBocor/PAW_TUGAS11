from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from .database import get_db
from .models import Item, Kategori, Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


class MatkulOut(MatkulIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class KategoriIn(BaseModel):
    nama: str = Field(min_length=3)


class KategoriOut(KategoriIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ItemIn(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    judul: str = Field(min_length=3)
    kategori_id: int = Field(ge=1, alias="kategoriId")
    kabupaten: str = Field(min_length=3)
    harga_tiket: int = Field(ge=0, alias="hargaTiket")
    jam_buka: str = Field(min_length=1, alias="jamBuka")


class ItemOut(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int
    judul: str
    kategori: str
    kategori_id: int = Field(serialization_alias="kategoriId")
    kabupaten: str
    harga_tiket: int = Field(serialization_alias="hargaTiket")
    jam_buka: str = Field(serialization_alias="jamBuka")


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


def ke_item_out(item: Item) -> dict:
    return {
        "id": item.id,
        "judul": item.judul,
        "kategori": item.kategori.nama,
        "kategori_id": item.kategori_id,
        "kabupaten": item.kabupaten,
        "harga_tiket": item.harga_tiket,
        "jam_buka": item.jam_buka,
    }


@app.get("/kategori", response_model=list[KategoriOut])
def daftar_kategori(db: DB):
    return db.scalars(select(Kategori).order_by(Kategori.id)).all()


@app.post("/kategori", response_model=KategoriOut, status_code=201)
def tambah_kategori(m: KategoriIn, db: DB):
    sudah_ada = db.scalars(
        select(Kategori).where(Kategori.nama == m.nama)
    ).first()
    if sudah_ada is not None:
        raise HTTPException(
            status_code=409, detail=f"Kategori {m.nama} sudah ada"
        )
    baru = Kategori(nama=m.nama)
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return {"id": baru.id, "nama": baru.nama}


@app.get("/item", response_model=list[ItemOut])
def daftar_item(db: DB, kategori_id: int | None = None):
    q = select(Item).options(joinedload(Item.kategori))
    if kategori_id is not None:
        q = q.where(Item.kategori_id == kategori_id)
    q = q.order_by(Item.id)
    return [ke_item_out(i) for i in db.scalars(q).all()]


@app.get("/item/{item_id}", response_model=ItemOut)
def detail_item(item_id: int, db: DB):
    item = db.scalars(
        select(Item)
        .options(joinedload(Item.kategori))
        .where(Item.id == item_id)
    ).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    return ke_item_out(item)


@app.post("/item", response_model=ItemOut, status_code=201)
def tambah_item(m: ItemIn, db: DB):
    kategori = db.get(Kategori, m.kategori_id)
    if kategori is None:
        raise HTTPException(
            status_code=404,
            detail=f"Kategori {m.kategori_id} tidak ditemukan",
        )
    baru = Item(**m.model_dump())
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return ke_item_out(baru)


@app.put("/item/{item_id}", response_model=ItemOut)
def ubah_item(item_id: int, m: ItemIn, db: DB):
    item = db.scalars(
        select(Item)
        .options(joinedload(Item.kategori))
        .where(Item.id == item_id)
    ).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    if db.get(Kategori, m.kategori_id) is None:
        raise HTTPException(
            status_code=404,
            detail=f"Kategori {m.kategori_id} tidak ditemukan",
        )
    for field, value in m.model_dump().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return ke_item_out(item)


@app.delete("/item/{item_id}", status_code=204)
def hapus_item(item_id: int, db: DB):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    db.delete(item)
    db.commit()
    return Response(status_code=204)
