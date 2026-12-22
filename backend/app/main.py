
from fastapi import FastAPI

app = FastAPI(
    title="NorthStar AI-QE Platform API",
    description="Enterprise Agentic Quality Engineering platform for NorthStar Bank.",
    version="0.1.0",
)


@app.get("/health", tags=["Platform"])
async def health_check():
    return {
        "status": "healthy",
        "platform": "NorthStar AI-QE",
        "environment": "local",
    }


@app.get("/", tags=["Platform"])
async def root():
    return {
        "message": "Welcome to the NorthStar AI-QE Platform",
        "docs": "/docs",
    }
