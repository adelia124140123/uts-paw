from sqlalchemy import String, ForeignKey, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

class Kategori(Base):                       # tabel kategori
    __tablename__ = "kategori"
    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(50), unique=True)

class Item(Base):                           # tabel alat
    __tablename__ = "item"
    __table_args__ = (                      # aturan isi kolom
        CheckConstraint("jumlah >= 1", name="ck_jumlah"),
        CheckConstraint("kondisi IN ('Baik','Rusak Ringan','Perlu Kalibrasi')", name="ck_kondisi"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    judul: Mapped[str] = mapped_column(String(100))
    kode_alat: Mapped[str] = mapped_column(String(12), unique=True)
    jumlah: Mapped[int]
    kondisi: Mapped[str] = mapped_column(String(20))
    kategori_id: Mapped[int] = mapped_column(ForeignKey("kategori.id"))
    kategori: Mapped[Kategori] = relationship()