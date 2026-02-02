from fastapi import APIRouter

router = APIRouter()

@router.get("/health", tags=["health"])
async def health():
    return {"status": "healthy"}

@router.get("/hello")
async def hello_world():
    return {"message": "Hello from fastapi-agent-service!"}
