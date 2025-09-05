from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

"""
Postgresql connection
from sqlalchemy.orm import DeclarativeBase
# SQL_ALCHEMY_DB_URL = 'postgresql://username:password@hostname/databasename'


# engine = create_engine(SQL_ALCHEMY_DB_URL)
Base = DeclarativeBase()

sessionlocal = sessionmaker(autoflush=False,auto_commit=False,bind = engine)

"""


sqlite_file_name = "database_file_name"
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

# Create a session
SessionLocal = sessionmaker(autoflush=False,autocommit=False,bind = engine)

# Define base class
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
 



