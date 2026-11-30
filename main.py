from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Event(BaseModel):
    name: str
    description: str
    priority: int


@app.get("/")
async def root():
    return {"status": "running"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/events")
async def create_event(event: Event):
    return {"message": "Event received"}


@app.get("/info")
async def info_check():
    return {
        "name": "Backend Core",
        "version": "1.0.0",
        "environment": "development"
    }
