from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.coordinate import router as coordinate_router
from app.api.v1.products import router as products_router
from app.core.config import settings

app = FastAPI(title="Furniture Coordinator API", version="0.1.0")

# 開発中のフロントエンドから接続できるように CORS を許可する
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(coordinate_router, prefix=settings.api_prefix, tags=["coordinate"])
app.include_router(products_router, prefix=settings.api_prefix, tags=["products"])


@app.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    """死活確認用のヘルスチェック。"""
    return {"status": "ok"}
