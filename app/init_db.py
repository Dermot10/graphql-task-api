from app.database import Base, engine
from app import models


def create_table():
    Base.metadata.create_all(bind=engine)
    print("Table creation complete")
