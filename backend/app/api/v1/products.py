from fastapi import APIRouter
from pydantic import BaseModel

from app.services.coordinate_service import CoordinateService

router = APIRouter()


class ProductResponse(BaseModel):
    id: int
    name: str
    category: str
    price: int
    score: int
    reason: str
    url: str


@router.get("/products", response_model=list[ProductResponse])
async def list_products() -> list[ProductResponse]:
    service = CoordinateService()
    products = await service.list_products()
    return [ProductResponse(**product) for product in products]
