
from fastapi import FastAPI

app = FastAPI(
    title="PocketPilot API",
    description="Backend API for PocketPilot - Agentic AI",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to PocketPilot Backend!",
        "status": "Running successfully"
    }
