from sqlalchemy import Column, ForeignKey, Integer, String, Text
from sqlalchemy.types import UUID, UserDefinedType

from app.database import Base


class Vector(UserDefinedType):
    cache_ok = True

    def get_col_spec(self, **kw):
        return "vector"


class CodeEntity(Base):
    __tablename__ = "code_entities"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True)
    file_id = Column(UUID(as_uuid=True), ForeignKey("files.id"), nullable=False, index=True)
    type = Column(String, nullable=False, index=True)
    name = Column(String, nullable=False, index=True)
    signature = Column(Text, nullable=True)
    start_line = Column(Integer, nullable=False)
    end_line = Column(Integer, nullable=False)
    docstring = Column(Text, nullable=True)
    embedding = Column(Vector, nullable=True)
