from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
Base = declarative_base()

DB_URL = 'mysql+pymysql://root:hoang@localhost:3306/patient_db'

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()