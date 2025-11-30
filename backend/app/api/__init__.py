"""
API Routes module.

For Angular developers:
- Think of this as your app-routing.module.ts
- APIRouter is like RouterModule in Angular
"""

from fastapi import APIRouter
from app.api.endpoints import resume, agent

router = APIRouter()

# Include endpoint routers - similar to lazy-loaded feature modules
router.include_router(resume.router, prefix="/resume", tags=["resume"])
router.include_router(agent.router, prefix="/agent", tags=["agent"])
