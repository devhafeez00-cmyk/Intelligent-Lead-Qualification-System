from fastapi import FastAPI
from app.api.v1.api import api_router

app = FastAPI(
    title="Intelligent Lead Qualification System",
    version="1.0.0"
)

app.include_router(api_router)

@app.get("/")
def root():
    return {
        "status": "running",
        "project": "Intelligent Lead Qualification System"
    }