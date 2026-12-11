from fastapi import APIRouter

from app.schemas.addition import AdditionRequest, AdditionResponse
from app.services.addition import add_numbers

router = APIRouter(tags=["addition"])


@router.post("/addition", response_model=AdditionResponse)
def add(request: AdditionRequest) -> AdditionResponse:
    result = add_numbers(request.first_number, request.second_number)
    return AdditionResponse(result=result)
