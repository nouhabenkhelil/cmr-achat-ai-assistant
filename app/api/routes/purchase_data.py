from fastapi import APIRouter, Depends

from app.repositories.purchase_repository import PurchaseRepository, get_purchase_repository
from app.schemas.purchase_data_schema import ExcelDataProfile

router = APIRouter()


@router.get("/purchases/data-profile", response_model=ExcelDataProfile)
def get_purchase_data_profile(
    purchase_repository: PurchaseRepository = Depends(get_purchase_repository),
) -> ExcelDataProfile:
    return purchase_repository.get_data_profile()
