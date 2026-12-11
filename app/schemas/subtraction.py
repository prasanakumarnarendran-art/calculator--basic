from pydantic import BaseModel


class SubtractionRequest(BaseModel):
    first_number: float
    second_number: float


class SubtractionResponse(BaseModel):
    result: float
