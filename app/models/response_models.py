from pydantic import BaseModel

class ChatResponse(BaseModel):
    response:str
    model_used:str
    tier:str
