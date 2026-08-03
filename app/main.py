from fastapi import FastAPI
from fastapi import Depends
from fastapi.responses import StreamingResponse
from app.model.request import AskRequest
from app.model.response import AskResponse
from app.services.openai_service import OpenAIService
from app.services.ai_service import AIService
from app.core.dependencies import get_openai_service, get_ai_service
from app.core.settings import settings


app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Hello! welcome to your home !!!!"}

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.get("/env")
def envCong():
    return {
        "app_name":settings.app_name,
        "app_environment":settings.environment,
        "model_name":settings.openai_model,
    }

@app.post("/ask", response_model=AskResponse)
def ask(request : AskRequest, service: AIService=Depends(get_ai_service)):
    #return service.stream(request)
    generator = service.stream(request)
    return StreamingResponse(generator,media_type="text/plain")