from sqlalchemy import UUID, Column, DateTime, ForeignKey, Integer, Text, func

from app.database import Base


class ProjectSummary(Base):
    __tablename__ = "project_summaries"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True)
    repository_id = Column(UUID(as_uuid=True), ForeignKey("repositories.id"), unique=True, nullable=False, index=True)
    content = Column(Text, nullable=False)
    generated_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
