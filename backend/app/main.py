from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import models
from app.config import settings
from app.database import Base, engine
from app.routers import auth

# Creates tables if they do not exist (Alembic migrations come later)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    description="Educational healthcare information platform. Not a substitute for professional medical advice.",
    version="0.2.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)


@app.get("/api/health")
def health_check():
    return {"status": "ok", "app": settings.app_name}
