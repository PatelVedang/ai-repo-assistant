from app.database import Base
from sqlalchemy import Column, Integer, String

class TestDB(Base):
    __tablename__ = "test_db"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String, index=True)