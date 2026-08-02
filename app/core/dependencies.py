from app.services.openai_service import OpenAIService
from app.services.ai_service import AIService

def get_openai_service():
    return OpenAIService()

def get_ai_service():
    openai = get_openai_service()
    return AIService(openai)