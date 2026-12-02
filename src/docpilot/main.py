from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="DocPilot")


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
    return VersionResponse(name="docpilot",version="0.1.0")