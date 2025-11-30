"""
Pydantic schemas for data validation and serialization.

For Angular/Flutter developers:
- Pydantic models are like TypeScript interfaces with runtime validation
- BaseModel is similar to a Dart class with json serialization
- Field() is like decorators in class-validator or @JsonKey in Dart
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum


class AgentStep(str, Enum):
    """Agent workflow steps"""
    ANALYZING = "analyzing"
    QUESTIONING = "questioning"
    CUSTOMIZING = "customizing"
    COMPLETED = "completed"


class JobDescriptionRequest(BaseModel):
    """Request payload for job description submission"""
    job_description: str = Field(
        ...,
        description="The job description text to analyze",
        min_length=10
    )
    resume_text: Optional[str] = Field(
        None,
        description="Current resume text (optional if file uploaded separately)"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "job_description": "We're looking for a Senior Flutter Developer with 3+ years experience...",
                "resume_text": "Ankit Kumar - Flutter Developer with 3 years of experience..."
            }
        }


class ResumeGap(BaseModel):
    """Represents a gap between resume and job requirements"""
    requirement: str = Field(..., description="The job requirement")
    current_status: str = Field(..., description="What the resume currently shows")
    suggestion: str = Field(..., description="How to address this gap")
    priority: str = Field(..., description="Priority level: high, medium, low")


class ResumeAnalysisResponse(BaseModel):
    """Response after analyzing resume against job description"""
    session_id: str = Field(..., description="Unique session identifier")
    matched_skills: List[str] = Field(default_factory=list, description="Skills that match")
    missing_skills: List[str] = Field(default_factory=list, description="Skills missing from resume")
    gaps: List[ResumeGap] = Field(default_factory=list, description="Detailed gap analysis")
    match_score: float = Field(..., description="Overall match percentage (0-100)")
    next_step: AgentStep = Field(default=AgentStep.QUESTIONING)


class Question(BaseModel):
    """A clarifying question for the user"""
    id: str = Field(..., description="Unique question identifier")
    question: str = Field(..., description="The question text")
    context: str = Field(..., description="Why this question is being asked")
    required: bool = Field(default=True, description="Whether an answer is required")


class QuestionRequest(BaseModel):
    """Request to get next set of questions"""
    session_id: str = Field(..., description="Session identifier from analysis")


class QuestionResponse(BaseModel):
    """Response with clarifying questions"""
    session_id: str
    questions: List[Question]
    has_more: bool = Field(default=False, description="Whether more questions will follow")


class Answer(BaseModel):
    """User's answer to a question"""
    question_id: str
    answer: str


class CustomizationRequest(BaseModel):
    """Request to customize resume with answers"""
    session_id: str
    answers: List[Answer]

    class Config:
        json_schema_extra = {
            "example": {
                "session_id": "abc-123",
                "answers": [
                    {
                        "question_id": "q1",
                        "answer": "Yes, I led a team of 4 developers on the payment module"
                    }
                ]
            }
        }


class CustomizationResponse(BaseModel):
    """Response with customized resume"""
    session_id: str
    customized_resume: str = Field(..., description="The modified resume text")
    changes_made: List[str] = Field(default_factory=list, description="Summary of changes")
    additional_questions: Optional[List[Question]] = Field(
        None,
        description="Additional questions if needed"
    )
    status: AgentStep


class AgentState(BaseModel):
    """
    State management for the LangGraph agent.

    For Flutter/BLoC developers:
    - This is like your State class in BLoC pattern
    - LangGraph will manage state transitions automatically
    - Similar to how Riverpod or BLoC manages state
    """
    session_id: str
    job_description: str
    resume_text: str

    # Analysis results
    matched_skills: List[str] = Field(default_factory=list)
    missing_skills: List[str] = Field(default_factory=list)
    gaps: List[ResumeGap] = Field(default_factory=list)
    match_score: float = 0.0

    # Questions and answers
    questions: List[Question] = Field(default_factory=list)
    answers: Dict[str, str] = Field(default_factory=dict)

    # Customization
    customized_resume: Optional[str] = None
    changes_made: List[str] = Field(default_factory=list)

    # Agent control
    current_step: AgentStep = AgentStep.ANALYZING
    needs_more_questions: bool = False

    # Metadata
    metadata: Dict[str, Any] = Field(default_factory=dict)

    class Config:
        use_enum_values = True
