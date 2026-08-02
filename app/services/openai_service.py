from openai import OpenAI
from app.core.settings import settings
class OpenAIService:
    def __init__(self):
        self.client = OpenAI(
            api_key = settings.openai_api_key,
            base_url = settings.openai_base_url
            )
        self.model=settings.openai_model


    def ask(self, prompt:str) -> str :
        if settings.use_mock_openai:
            return f"Mock AI response : {prompt}"

        return "Real OpenAI Call ---> TODO"
             
