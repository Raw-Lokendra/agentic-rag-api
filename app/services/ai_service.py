from app.model.request import AskRequest
from app.model.response import AskResponse
class AIService:
    def ask(self, askRequest:AskRequest)-> AskResponse:
        answer = f"Youa asked : {askRequest.prompt}"
        return AskResponse(answer=answer)