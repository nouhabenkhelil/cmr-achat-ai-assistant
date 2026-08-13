from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "CMR Achat AI Assistant",
        "version": "0.1.0",
    }
