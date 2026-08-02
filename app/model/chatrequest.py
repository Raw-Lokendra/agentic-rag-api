from pydantic import BaseModel
from app.model.chatmessage import ChatMessage
class ChatRequest(BaseModel):
    messages: list[ChatMessage]
    model:str
    temperature:float