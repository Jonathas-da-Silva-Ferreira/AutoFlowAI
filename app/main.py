from fastapi import FastAPI
from app.routes import emails


app = FastAPI(title="AutoFlow AI")

app.include_router(emails.router, prefix="/emails")

@app.get("/")
def home():
    return {"Message": "AutoFlowAI is running"}
