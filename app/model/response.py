from pydantic import BaseModel
from typing import Optional

class UsageResponse(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


class AskResponse(BaseModel):
    answer : str
    usage : Optional[UsageResponse] = None