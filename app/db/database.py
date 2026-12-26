from sqlalchemy import create_engine, URL
from sqlalchemy.orm import Session,sessionmaker
from app.core.config import settings
from collections.abc import Generator


# creating the database url using the components

DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=settings.DB_USERNAME,
    password=settings.DB_PASSWORD,
    host=settings.DB_HOST,
    port=settings.DB_PORT,
    database=settings.DB_NAME
)

# creating the engine

engine = create_engine(
    DATABASE_URL,
    echo=True
)

# creating a session blueprint

SessionLocal = sessionmaker(
    bind = engine,
    autocommit = False,
    autoflush = False
)


# creating a local session
def get_db() -> Generator[Session,None,None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()