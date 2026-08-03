from app.model.request import AskRequest
from app.model.response import AskResponse
from app.services.openai_service import OpenAIService
class AIService:
    def __init__(self, openai_service: OpenAIService):
        self.openai_service=openai_service
                
    def ask(self, askRequest:AskRequest)-> AskResponse:
        result = self.openai_service.ask(askRequest.prompt)
        return AskResponse(answer=result["answer"],usage=result["usage"])