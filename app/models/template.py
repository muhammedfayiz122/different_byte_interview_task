from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = "message_template"

    id = Column(String, primary_key=True, index=True)
    name = Column(String)
    message = Column(String)
    email = Column(String)