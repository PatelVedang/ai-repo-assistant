from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ModuleSummary(BaseModel):
    id: UUID | None = None
    repository_id: UUID
    path: str
    content: str
    generated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
