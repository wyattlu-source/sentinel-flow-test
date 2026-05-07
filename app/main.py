from fastapi import FastAPI
from app.routers import health, items

app = FastAPI(title="Sentinel Flow API", version="0.1.0")

app.include_router(health.router)
app.include_router(items.router, prefix="/items", tags=["items"])
