from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

database_url = "postgresql://postgres:Tony3000@localhost:5432/office_db"

engine = create_engine(database_url)
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine,autoflush=False,autocommit=False)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        