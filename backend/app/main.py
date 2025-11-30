"""
FastAPI main application entry point.

For Angular/Flutter developers:
- This is like main.ts in Angular or main.dart in Flutter
- FastAPI uses decorators (@app.get, @app.post) similar to Angular's route decorators
- Dependency injection works similarly to Angular's DI system
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from app.api import router

# Load environment variables
load_dotenv()

# Create FastAPI app instance
app = FastAPI(
    title="Resume AI Customization Agent",
    description="An AI-powered agent that customizes resumes based on job descriptions",
    version="1.0.0",
)

# Configure CORS - similar to Angular's proxy.conf.json
# Allows frontend (Next.js) to communicate with backend
cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes - similar to routing modules in Angular
app.include_router(router, prefix="/api/v1")


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "Resume AI Customization Agent API",
        "version": "1.0.0"
    }


@app.get("/health")
async def health():
    """Health check for monitoring"""
    return {"status": "ok"}
