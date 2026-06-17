from fastapi import APIRouter

from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.leads import router as lead_router
from app.api.v1.endpoints.health import router as health_router
from app.api.v1.endpoints.ai_scoring import router as ai_router

api_router = APIRouter()

api_router.include_router(
    auth_router,
    prefix="/api/v1/auth",
    tags=["Authentication"]
)

api_router.include_router(
    lead_router,
    prefix="/api/v1/leads",
    tags=["Leads"]
)

api_router.include_router(
    health_router,
    prefix="/api/v1/health",
    tags=["Health"]
)

api_router.include_router(
    ai_router,
    prefix="/api/v1/ai",
    tags=["AI Scoring"]
)