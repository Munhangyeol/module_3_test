from fastapi import APIRouter
from app.schemas.common import ResponseMessage

router = APIRouter(tags=["Health"])


@router.get("/health", response_model=ResponseMessage)
async def health_check():
    """
    Health check endpoint.
    Returns server status.
    """
    return ResponseMessage(
        message="Firewall Monitor API is running",
        success=True
    )


@router.get("/", response_model=ResponseMessage)
async def root():
    """
    Root endpoint.
    Returns API information.
    """
    return ResponseMessage(
        message="Firewall Monitor API - Use /docs for API documentation",
        success=True
    )
