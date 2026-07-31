from fastapi import FastAPI
from app.model.request import AskRequest

app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Hello! welcome to your home !!!!"}

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.post("/ask")
def ask(askRequest : AskRequest):
    return {"Received" : askRequest.prompt};

