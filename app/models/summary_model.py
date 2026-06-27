from sqlalchemy import UUID, Column, DateTime, ForeignKey, Integer, Text, func

from app.database import Base


class Summary(Base):
    __tablename__ = "summaries"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True)
    file_id = Column(UUID(as_uuid=True), ForeignKey("files.id"), unique=True, nullable=False, index=True)
    content = Column(Text, nullable=False)
    generated_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
