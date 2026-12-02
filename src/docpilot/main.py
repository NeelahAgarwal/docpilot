from importlib.metadata import version as package_version

from fastapi import FastAPI
from pydantic import BaseModel

APP_VERSION = package_version("docpilot")

app = FastAPI(title="DocPilot", version=APP_VERSION)


class HealthResponse(BaseModel):
    status: str


class VersionResponse(BaseModel):
    name: str
    version: str


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")


@app.get("/version", response_model=VersionResponse)
def version() -> VersionResponse:
    return VersionResponse(name="docpilot", version=APP_VERSION)
