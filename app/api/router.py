
from fastapi import APIRouter
from app.api.routes import health
from app.api.routes import welcome
from app.api.routes import students

api_router = APIRouter()

api_router.include_router(
    health.router,
    tags=["Health"]
)

api_router.include_router(
    welcome.router,
    tags=["welcome"]
)

api_router.include_router(
    students.router,
    tags=["student"]
)