from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API KRS")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


class MatkulOut(MatkulIn):
    id: int


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}

@app.get("/matkul")
def daftar_matkul(sks: int | None = None, batas: int = 10):
    # A = digit terakhir NIM 124140145 = 5, jadi batas bawaan = 5 + A = 10
    hasil = DATA
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return hasil[:batas]


@app.get("/matkul/{kode}")
def detail_matkul(kode: str):
    for m in DATA:
        if m["kode"] == kode:
            return m
    raise HTTPException(
        status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan"
    )


@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(m: MatkulIn):
    if any(x["kode"] == m.kode for x in DATA):
        raise HTTPException(
            status_code=409, detail=f"Kode {m.kode} sudah ada"
        )
    baru = {"id": len(DATA) + 1, **m.model_dump()}
    DATA.append(baru)
    return baru


@app.put("/matkul/{kode}")
def ubah_matkul(kode: str, m: MatkulIn):
    for x in DATA:
        if x["kode"] == kode:
            x.update(m.model_dump())
            return x
    raise HTTPException(
        status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan"
    )


@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    for i, x in enumerate(DATA):
        if x["kode"] == kode:
            del DATA[i]
            return Response(status_code=204)
    raise HTTPException(
        status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan"
    )
