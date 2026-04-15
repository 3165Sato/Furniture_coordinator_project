from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.coordinate_service import CoordinateService

router = APIRouter()


class CoordinateRequest(BaseModel):
    prompt: str = Field(min_length=1, description="Natural language input from the user")


class CoordinateProduct(BaseModel):
    id: int
    name: str
    category: str
    price: int
    score: int
    reason: str
    url: str


class CoordinateResponse(BaseModel):
    summary: str
    products: list[CoordinateProduct]


@router.post("/coordinate", response_model=CoordinateResponse)
async def create_coordinate(payload: CoordinateRequest) -> CoordinateResponse:
    service = CoordinateService()
    result = await service.generate(payload.prompt)
    return CoordinateResponse(**result)
