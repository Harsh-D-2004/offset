from datetime import datetime
from pydantic import BaseModel

class Event(BaseModel):
    id: int
    state: str
    timestamp: datetime