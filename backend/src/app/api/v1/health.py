import os
from pathlib import Path

from fastapi import FastAPI
from dotenv import load_dotenv

from app.api.router import api_router

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

app = FastAPI()
app.include_router(api_router, prefix=os.environ.get("API_V1_PREFIX", "/api/v1"))

@app.get("/health")
def read_root():
    return {
    "message": "Health check passed! The application is running successfully."
    }
