from fastapi import FastAPI

from app.api.v1.coordinate import router as coordinate_router
from app.api.v1.products import router as products_router
from app.core.config import settings

app = FastAPI(title="Furniture Coordinator API", version="0.1.0")

app.include_router(coordinate_router, prefix=settings.api_prefix, tags=["coordinate"])
app.include_router(products_router, prefix=settings.api_prefix, tags=["products"])


@app.get("/", tags=["meta"])
async def root() -> dict[str, str]:
    return {"message": "Furniture Coordinator API is running"}
