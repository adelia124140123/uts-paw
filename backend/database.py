import os                                   # baca environment variable
from dotenv import load_dotenv              # pembaca .env
from sqlalchemy import create_engine        # pembuat koneksi
from sqlalchemy.orm import sessionmaker, DeclarativeBase

load_dotenv()                               # muat .env
engine = create_engine(os.environ["DATABASE_URL"])  # koneksi
SessionLocal = sessionmaker(bind=engine)    # pabrik sesi

class Base(DeclarativeBase):                # induk model
    pass