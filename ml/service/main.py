from fastapi import FastAPI

from ml.service.config import get_settings
from ml.service.routes import explain, health, score

settings = get_settings()

app = FastAPI(
    title=settings.service_name,
    version=settings.api_version,
    description="Stateless scoring and explanation service called by the Spring Boot backend.",
)

app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(score.router, prefix="/score", tags=["score"])
app.include_router(explain.router, prefix="/explain", tags=["explain"])
