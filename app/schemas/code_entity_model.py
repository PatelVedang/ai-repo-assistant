from uuid import UUID

from pydantic import BaseModel, ConfigDict


class CodeEntity(BaseModel):
    id: UUID | None = None
    file_id: UUID
    type: str
    name: str
    signature: str | None = None
    start_line: int
    end_line: int
    docstring: str | None = None
    embedding: list[float] | None = None

    model_config = ConfigDict(from_attributes=True)
