from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database.models import Base

engine = create_engine("sqlite:///app/database/db.sqlite3")

SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)