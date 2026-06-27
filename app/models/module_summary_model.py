from sqlalchemy import UUID, Column, DateTime, ForeignKey, Integer, String, Text, func

from app.database import Base


class ModuleSummary(Base):
    __tablename__ = "module_summaries"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True)
    repository_id = Column(UUID(as_uuid=True), ForeignKey("repositories.id"), nullable=False, index=True)
    path = Column(String, nullable=False, index=True)
    content = Column(Text, nullable=False)
    generated_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
