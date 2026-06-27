from pydantic import BaseModel, ConfigDict


class TestDB(BaseModel):
    id: int | None = None
    name: str | None = None
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)
