from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

# 🚀 Force environment variables to sync from .env
load_dotenv(override=True)

from app.routes import chat

app = FastAPI(title="AI Mental Health Chatbot", description="A FastAPI project providing mental health support.")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(chat.router, prefix="/chat", tags=["Chat"])

@app.get("/health", tags=["System"])
async def health_check():
    """Service health check endpoint."""
    return {"status": "ok", "service": "Mental Health Chatbot API"}

# Serve static files for the frontend
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
