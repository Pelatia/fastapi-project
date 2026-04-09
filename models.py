from sqlalchemy import Column, Integer, String
from database import Base

class Road(Base):
    __tablename__ = "roads"

    id = Column(Integer, primary_key=True, index=True)
    city = Column(String)
    traffic = Column(String)