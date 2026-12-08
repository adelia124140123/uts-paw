import json                                  # pembaca JSON
from database import SessionLocal            # pabrik sesi
from models import Item, Kategori            # model

with open("../app/public/data/koleksi.json", encoding="utf-8") as f:
    data = json.load(f)                      # baca 10 alat lamamu

with SessionLocal() as db:
    kat = {n: Kategori(nama=n) for n in {a["kategori"] for a in data}}  # kategori unik
    for a in data:                           # tiap alat
        db.add(Item(judul=a["judul"], kode_alat=a["kodeAlat"], jumlah=a["jumlah"],
                    kondisi=a["kondisi"], kategori=kat[a["kategori"]]))
    db.commit()                              # simpan