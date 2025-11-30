"""
Resume endpoint handlers.

For Angular developers:
- These are like controller methods in Angular
- @router.post is like @Post() decorator in NestJS
- Dependency injection works similarly
"""

from fastapi import APIRouter, HTTPException, UploadFile, File
from typing import Optional
import uuid

from app.models.schemas import (
    JobDescriptionRequest,
    ResumeAnalysisResponse,
    AgentStep,
)

router = APIRouter()

# In-memory storage for demo (replace with database in production)
# Similar to a service with BehaviorSubject in Angular
sessions = {}


@router.post("/analyze", response_model=ResumeAnalysisResponse)
async def analyze_resume(request: JobDescriptionRequest):
    """
    Analyze resume against job description.

    For Angular developers:
    - This is like a POST endpoint in your API service
    - FastAPI automatically validates the request body using Pydantic
    - Similar to how Angular validates forms with Validators
    """
    try:
        # Generate session ID
        session_id = str(uuid.uuid4())

        # Store session (in production, use a database)
        sessions[session_id] = {
            "job_description": request.job_description,
            "resume_text": request.resume_text or "",
            "step": AgentStep.ANALYZING.value,
        }

        # For now, return a mock response
        # In the next endpoint, we'll integrate with the LangGraph agent
        return ResumeAnalysisResponse(
            session_id=session_id,
            matched_skills=["Flutter", "Dart", "MVVM", "Clean Architecture"],
            missing_skills=["React", "Next.js", "TypeScript"],
            gaps=[],
            match_score=65.0,
            next_step=AgentStep.QUESTIONING,
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    """
    Upload resume file (PDF or DOCX).

    For Angular developers:
    - Similar to file upload in Angular with FormData
    - UploadFile is FastAPI's built-in type for file handling
    """
    try:
        # Validate file type
        allowed_types = ["application/pdf", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"]
        if file.content_type not in allowed_types:
            raise HTTPException(
                status_code=400,
                detail="Only PDF and DOCX files are supported"
            )

        # Read file content
        content = await file.read()

        # TODO: Extract text from PDF/DOCX
        # For now, return placeholder
        return {
            "filename": file.filename,
            "size": len(content),
            "message": "File uploaded successfully. Text extraction will be implemented."
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/session/{session_id}")
async def get_session(session_id: str):
    """
    Get session details.

    For Angular developers:
    - This is a GET endpoint with route parameter
    - Similar to: @Get(':id') in NestJS
    """
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")

    return sessions[session_id]
