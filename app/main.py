from fastapi import FastAPI
from app.model.request import AskRequest
from app.model.response import AskResponse


app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Hello! welcome to your home !!!!"}

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.post("/ask", response_model=AskResponse)
def ask(askRequest : AskRequest):
    #return {"Received" : askRequest.prompt};
    return AskResponse(answer= f"you asked : {askRequest.prompt}")