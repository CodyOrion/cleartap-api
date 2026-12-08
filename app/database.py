import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Reads my .env
load_dotenv()

# Manages the database connections
engine = create_engine(os.environ["DATABASE_URL"])

# Makes the local session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    # With means that the session will be closed after the request is done
    with SessionLocal() as db:
        yield db