from fastapi import FastAPI
from fastapi import Depends
from app.model.request import AskRequest
from app.model.response import AskResponse
from app.services.openai_service import OpenAIService
from app.core.dependencies import get_openai_service


app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Hello! welcome to your home !!!!"}

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.post("/ask", response_model=AskResponse)
def ask(askRequest : AskRequest, openAIService: OpenAIService=Depends(get_openai_service)):
    answer=openAIService.ask(askRequest.prompt)
    return AskResponse(answer= answer)