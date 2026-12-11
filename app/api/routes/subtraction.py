from fastapi import APIRouter

from app.schemas.subtraction import SubtractionRequest, SubtractionResponse
from app.services.subtraction import subtract_numbers

router = APIRouter(tags=["subtraction"])


@router.post("/subtraction", response_model=SubtractionResponse)
def subtract(request: SubtractionRequest) -> SubtractionResponse:
    result = subtract_numbers(request.first_number, request.second_number)
    return SubtractionResponse(result=result)
