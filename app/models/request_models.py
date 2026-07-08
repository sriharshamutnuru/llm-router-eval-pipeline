from typing import Optional
from pydantic import BaseModel


class ChatRequest(BaseModel):
    query: str
    model: Optional[str] = None