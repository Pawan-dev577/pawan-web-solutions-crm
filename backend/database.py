from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite database file ka path (baad mein ek line badalkar PostgreSQL se bhi jud jayega)
SQLALCHEMY_DATABASE_URL = "sqlite:///./pawan_crm_pro.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


# Har API request ke liye clean database session dene wala dependency function
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()