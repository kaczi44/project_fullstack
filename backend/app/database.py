from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Import URL from DB config
from app.core.config import DATABASE_URL

# base class for models
Base = declarative_base()

# connection engine to the database
engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
