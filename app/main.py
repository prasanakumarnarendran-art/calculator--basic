from fastapi import FastAPI

from app.api.routes.addition import router as addition_router
from app.api.routes.subtraction import router as subtraction_router

app = FastAPI(
    title="Calculator API",
    description="A calculator API with addition and subtraction.",
    version="1.0.0",
)

app.include_router(addition_router, prefix="/api/v1")
app.include_router(subtraction_router, prefix="/api/v1")


@app.get("/", tags=["health"])
def read_root() -> dict[str, str]:
    return {"message": "Calculator API is running"}
