from fastapi import APIRouter
from app.api.routes.health import router as health_router
from app.api.routes.labs import router as labs_router
from app.api.routes.attempts import router as attempts_router

api_router = APIRouter()

api_router.include_router(health_router)
api_router.include_router(labs_router)
api_router.include_router(attempts_router)