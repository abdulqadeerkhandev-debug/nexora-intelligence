
from fastapi import FastAPI

from config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Your Company Brain — Enterprise AI Assistant",
    version="0.1.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Nexora Intelligence"
    }


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "application": "Nexora"
    }

@app.get("/about")
async def about():
    return {
        "project": "Nexora",
        "purpose": "Enterprise AI Engineering Intelligence",
        "stage": "Development"
    }
