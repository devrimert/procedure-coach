import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set.")

engine = create_engine(DATABASE_URL, echo=False) #connection engine to db
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) #request based db session
Base = declarative_base()   #orm simple class

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()