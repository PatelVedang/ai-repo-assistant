from sqlalchemy import Column, DateTime, Integer, String, func

from app.database import Base


class Repository(Base):
    __tablename__ = "repositories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    git_url = Column(String, nullable=False)
    default_branch = Column(String, nullable=False)
    last_indexed_at = Column(DateTime(timezone=True), nullable=True)
    status = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
