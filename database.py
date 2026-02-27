from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, sessionmaker


engine = create_engine("sqlite:///./main.db")

LocalSession = sessionmaker(engine)

class Base(DeclarativeBase):
    pass

def get_db():
    db = LocalSession()
    try:
     yield db
    finally:
        db.close()














