from fastapi import FastAPI

app = FastAPI(title="AutoFlow AI")

@app.get("/")
def home():
    return {"Message": "AutoFlowAI is running"}