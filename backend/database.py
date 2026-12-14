import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Render par DATABASE_URL milega (Neon PostgreSQL), local par SQLite chalega
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./pawan_crm_pro.db")

# Agar link 'postgres://' se shuru ho to SQLAlchemy ke liye 'postgresql://' bana do
if SQLALCHEMY_DATABASE_URL.startswith("postgres://"):
    SQLALCHEMY_DATABASE_URL = SQLALCHEMY_DATABASE_URL.replace("postgres://", "postgresql://", 1)

# SQLite ke liye 'check_same_thread' zaroori hai, PostgreSQL ke liye nahi
if SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
    )
else:
    engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Har API request ke liye clean database session dene wala dependency function
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()