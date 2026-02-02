from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import routes
from app.core.config import settings

def create_app() -> FastAPI:
    application = FastAPI(
        title=settings.PROJECT_NAME,
        description="A simple fastapi service that can easily be extended upon, to add agentic functionalities",
        version="0.1.0",
    )

    # Set all CORS enabled origins
    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, change this to your frontend domain
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(routes.router, prefix=settings.API_V1_STR)

    return application

app = create_app()
