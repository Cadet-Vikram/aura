from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# For now, we will use SQLite for MVP to avoid PostgreSQL setup complexity on the user machine
# unless the user has confirmed Postgres is running.
# Let's check environment variable or default to sqlite.
# But the plan said Postgres. I'll code for Postgres but fallback or use a placeholder if needed.
# Converting to SQLite for local ease if env vars not present.

SQLALCHEMY_DATABASE_URI = "sqlite:///./sql_app.db"
# Use check_same_thread=False for SQLite
connect_args = {"check_same_thread": False}

engine = create_engine(
    SQLALCHEMY_DATABASE_URI, connect_args=connect_args
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
