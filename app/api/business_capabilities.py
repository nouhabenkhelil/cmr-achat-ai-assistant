from fastapi import APIRouter

from app.services.business_capability_service import BusinessCapabilityService

router = APIRouter(
    prefix="/capabilities",
    tags=["Business Capabilities"],
)

service = BusinessCapabilityService()


@router.get("")
def get_capabilities():
    return service.get_available_capabilities()
