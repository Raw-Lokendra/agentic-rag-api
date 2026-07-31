from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Hello! welcome to your home !!!!"}

@app.get("/health")
def health():
    return {"status":"healthy"}
