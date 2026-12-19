
from fastapi import FastAPI

from app.routes.hr import router as hr_router

app = FastAPI(
    title="Nexora Enterprise AI Platform",
    description="Enterprise HR AI Assistant powered by Microsoft Foundry",
    version="1.0.0",
)

app.include_router(hr_router)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Nexora Enterprise AI",
        "deployment": "CD Test Successful"
    }
