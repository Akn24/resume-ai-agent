"""
Pydantic models for request/response validation.

For Angular/Flutter developers:
- These are like TypeScript interfaces or Dart classes with validation
- Pydantic provides runtime validation and serialization
- Similar to class-validator in Angular or built_value in Flutter
"""

from app.models.schemas import (
    JobDescriptionRequest,
    ResumeAnalysisResponse,
    QuestionRequest,
    QuestionResponse,
    CustomizationRequest,
    CustomizationResponse,
    AgentState,
)

__all__ = [
    "JobDescriptionRequest",
    "ResumeAnalysisResponse",
    "QuestionRequest",
    "QuestionResponse",
    "CustomizationRequest",
    "CustomizationResponse",
    "AgentState",
]
