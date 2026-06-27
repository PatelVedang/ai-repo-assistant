from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict


class Repository(BaseModel):
    id: UUID | None = None
    name: str
    git_url: str
    default_branch: str
    last_indexed_at: datetime | None = None
    status: str
    created_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
