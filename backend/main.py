from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Item, Kategori
from ai import router as ai_router

app = FastAPI(title="API Inventaris Lab")
app.include_router(ai_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ItemIn(BaseModel):
    judul: str = Field(min_length=1, max_length=100)
    kategori: str
    kodeAlat: str = Field(min_length=1, max_length=12)
    jumlah: int = Field(ge=1)
    kondisi: str

def get_db():
    with SessionLocal() as db:
        yield db

def keluar(i: Item):
    return {"id": i.id, "judul": i.judul, "kategori": i.kategori.nama,
            "kodeAlat": i.kode_alat, "jumlah": i.jumlah, "kondisi": i.kondisi}

def cari(db: Session, id: int):
    item = db.get(Item, id)
    if item is None:
        raise HTTPException(404, "Alat tidak ditemukan")
    return item

def isi(db: Session, item: Item, d: ItemIn):
    kat = db.scalar(select(Kategori).where(Kategori.nama == d.kategori))
    if kat is None:
        raise HTTPException(422, "Kategori tidak dikenal")
    item.judul, item.kode_alat = d.judul, d.kodeAlat
    item.jumlah, item.kondisi, item.kategori = d.jumlah, d.kondisi, kat
    db.add(item)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Kode sudah dipakai atau data tidak valid")
    return keluar(item)

@app.get("/item")
def daftar(db: Session = Depends(get_db)):
    return [keluar(i) for i in db.scalars(select(Item).order_by(Item.id))]

@app.post("/item", status_code=201)
def tambah(d: ItemIn, db: Session = Depends(get_db)):
    return isi(db, Item(), d)

@app.put("/item/{id}")
def ubah(id: int, d: ItemIn, db: Session = Depends(get_db)):
    return isi(db, cari(db, id), d)

@app.delete("/item/{id}", status_code=204)
def hapus(id: int, db: Session = Depends(get_db)):
    db.delete(cari(db, id))
    db.commit()