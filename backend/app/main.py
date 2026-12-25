from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.api.v1.router import router as v1_router
from app.core.config import settings
from app.core.database import SessionDep
from app.core.errors import register_error_handlers

app = FastAPI(title="Circuit API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_error_handlers(app)
app.include_router(v1_router)


@app.get("/health")
def health() -> dict[str, str]:
    """Report that the server is running."""
    return {"status": "ok", "environment": settings.environment}


@app.get("/health/database")
def database_health(session: SessionDep) -> dict[str, str]:
    """Report that the database can be reached."""
    session.execute(text("select 1"))
    return {"status": "ok"}