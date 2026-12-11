from pydantic import BaseModel


class AdditionRequest(BaseModel):
    first_number: float
    second_number: float


class AdditionResponse(BaseModel):
    result: float
