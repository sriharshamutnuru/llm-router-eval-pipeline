from fastapi import FastAPI

from app.routers.health import router as health_router
from app.routers.chat import router as chat_router


app= FastAPI(
    title="LLM ROUTER API",
    version="1.0",
    description="LLM Model Router and Evaluation Pipeline"
)

app.include_router(health_router)
app.include_router(chat_router)