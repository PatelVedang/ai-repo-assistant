from sqlalchemy import Column, DateTime, ForeignKey, Integer, String

from app.database import Base


class File(Base):
    __tablename__ = "files"

    id = Column(Integer, primary_key=True, index=True)
    repository_id = Column(Integer, ForeignKey("repositories.id"), nullable=False, index=True)
    path = Column(String, nullable=False, index=True)
    language = Column(String, nullable=True)
    content_hash = Column(String, nullable=False)
    last_parsed_at = Column(DateTime(timezone=True), nullable=True)
