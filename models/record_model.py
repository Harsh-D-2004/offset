from pydantic import BaseModel
from .event_model import Event

class RecordCreate(BaseModel):
    project_name: str
    registry: str
    vintage: int
    quantity: int
    serial_number: str

class RecordResponse(BaseModel):
    id: str
    project_name: str
    registry: str
    vintage: int
    quantity: int
    serial_number: str
    event: list[Event]