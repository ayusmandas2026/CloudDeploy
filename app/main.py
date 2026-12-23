import os

from fastapi import FastAPI
from pydantic import BaseModel

from app import __version__

SERVICE_NAME = os.getenv("SERVICE_NAME", "clouddeploy-api")
APP_ENV = os.getenv("APP_ENV", "production")


class RootResponse(BaseModel):
    project: str
    message: str
    status: str
    environment: str


class HealthResponse(BaseModel):
    status: str


class VersionResponse(BaseModel):
    version: str
    service: str


app = FastAPI(
    title="CloudDeploy API",
    description="API for the CloudDeploy CI/CD deployment platform",
    version=__version__,
)


@app.get("/", response_model=RootResponse, tags=["General"])
def root() -> RootResponse:
    """Return service overview metadata."""
    return RootResponse(
        project="CloudDeploy",
        message="Containerized CI/CD Deployment Platform",
        status="running",
        environment=APP_ENV,
    )


@app.get("/health", response_model=HealthResponse, tags=["Operations"])
def health() -> HealthResponse:
    """Return service health status for container and load balancer probes."""
    return HealthResponse(status="healthy")


@app.get("/version", response_model=VersionResponse, tags=["Operations"])
def version() -> VersionResponse:
    """Return the active service name and version."""
    return VersionResponse(version=__version__, service=SERVICE_NAME)
