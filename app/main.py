from fastapi import FastAPI

from app.api.routes.addition import router as addition_router

app = FastAPI(
    title="Addition API",
    description="A calculator API with addition only.",
    version="1.0.0",
)

app.include_router(addition_router, prefix="/api/v1")


@app.get("/", tags=["health"])
def read_root() -> dict[str, str]:
    return {"message": "Addition API is running"}
