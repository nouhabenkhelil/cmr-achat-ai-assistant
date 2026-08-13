from fastapi import APIRouter

from app.schemas.column_mapping_schema import (
    FeatureRequirement,
    LogicalColumn,
    MappingAnalysisRequest,
    MappingAnalysisResponse,
)
from app.services.column_mapping_service import (
    analyze_feature_availability,
    get_candidate_logical_columns,
    get_feature_requirements,
)

router = APIRouter()


@router.get(
    "/purchases/mapping/candidate-columns",
    response_model=list[LogicalColumn],
)
def list_candidate_columns() -> list[LogicalColumn]:
    return get_candidate_logical_columns()


@router.get(
    "/purchases/mapping/feature-requirements",
    response_model=list[FeatureRequirement],
)
def list_feature_requirements() -> list[FeatureRequirement]:
    return get_feature_requirements()


@router.post(
    "/purchases/mapping/analyze",
    response_model=MappingAnalysisResponse,
)
def analyze_mapping(payload: MappingAnalysisRequest) -> MappingAnalysisResponse:
    return analyze_feature_availability(payload.available_logical_columns)
