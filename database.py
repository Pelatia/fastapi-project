from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Crée base de données SQLite
DATABASE_URL = "sqlite:///./roads.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()