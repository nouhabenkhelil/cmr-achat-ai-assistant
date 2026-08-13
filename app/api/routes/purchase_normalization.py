from fastapi import APIRouter, Depends

from app.repositories.purchase_repository import PurchaseRepository, get_purchase_repository
from app.schemas.data_normalization_schema import (
    ColumnMappingValidationRequest,
    ColumnMappingValidationResponse,
    NormalizedDataProfileRequest,
    NormalizedDataProfileResponse,
)
from app.services.data_normalization_service import validate_mapping_against_columns

router = APIRouter()


@router.post(
    "/purchases/data/normalization/validate",
    response_model=ColumnMappingValidationResponse,
)
def validate_column_mapping(
    payload: ColumnMappingValidationRequest,
) -> ColumnMappingValidationResponse:
    return validate_mapping_against_columns(
        raw_columns=payload.raw_columns,
        mapping=payload.mapping,
    )


@router.post(
    "/purchases/data/normalization/profile",
    response_model=NormalizedDataProfileResponse,
)
def get_normalized_data_profile(
    payload: NormalizedDataProfileRequest,
    purchase_repository: PurchaseRepository = Depends(get_purchase_repository),
) -> NormalizedDataProfileResponse:
    return purchase_repository.get_normalized_data_profile(
        mapping=payload.mapping,
        sheet_name=payload.sheet_name,
    )
