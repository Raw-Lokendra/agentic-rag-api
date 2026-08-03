from app.model.request import AskRequest
from app.model.response import AskResponse
from app.services.openai_service import OpenAIService
class AIService:
    def __init__(self, openai_service: OpenAIService):
        self.openai_service=openai_service
                
    #def stream(self, askRequest:AskRequest)-> AskResponse:
    def stream(self, askRequest:AskRequest):
        return self.openai_service.stream(askRequest.prompt)
        #return AskResponse(answer=result["answer"],usage=result["usage"])