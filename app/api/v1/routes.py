from fastapi import APIRouter

router = APIRouter()

@router.get("/health", tags=["health"])
async def health():
    return {"status": "healthy"}

@router.get("/hello", tags=["hello"])
async def hello():
    return {"message": "Hello World"}

@router.get("/num", tags=["num"])
async def hello():
    return {"message": "123"}
