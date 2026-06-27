from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class File(BaseModel):
    id: UUID | None = None
    repository_id: UUID
    path: str
    language: str | None = None
    content_hash: str
    last_parsed_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
