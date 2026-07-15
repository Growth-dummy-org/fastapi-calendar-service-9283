from pydantic import BaseModel


class Calendar(BaseModel):
    id: int
    name: str
    done: bool = False
    archived: str | None = None
