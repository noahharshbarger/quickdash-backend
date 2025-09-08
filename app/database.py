from sqlalchemy import create_engine, Metadata
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.rom import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./quickdash.db")

engine = create_engine(DATABASE_URL, connect_arge={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
metadata = Metadata()