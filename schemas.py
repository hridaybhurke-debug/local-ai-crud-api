
from pydantic import BaseModel


# Data required when creating a note
class NoteCreate(BaseModel):
    title: str
    content: str


# Data returned by the API
class NoteResponse(BaseModel):
    id: int
    title: str
    content: str

    model_config = {
        "from_attributes": True
    }
