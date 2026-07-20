from app.api.routes import explain, feedback, health, predict
from app.core.config import get_settings
from fastapi import FastAPI

settings = get_settings()

app = FastAPI(
    title=settings.project_name,
    version=settings.api_version,
    description="Banking RM recommendation API with hybrid ML and LLM explanation layers.",
)

app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(predict.router, prefix="/predict", tags=["predict"])
app.include_router(explain.router, prefix="/explain", tags=["explain"])
app.include_router(feedback.router, prefix="/feedback", tags=["feedback"])


@app.get("/")
def root() -> dict[str, str]:
    return {"service": settings.project_name, "status": "ready"}
