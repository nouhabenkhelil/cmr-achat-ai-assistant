from fastapi import APIRouter, Depends

from app.repositories.purchase_repository import PurchaseRepository, get_purchase_repository
from app.schemas.tool_execution_schema import ToolExecutionRequest, ToolExecutionResponse
from app.services.data_normalization_service import MappingValidationError
from app.services.purchase_analysis_service import MissingRequiredColumnsError
from app.services.tool_router import (
    ToolParameterValidationError,
    UnsupportedPurchaseToolError,
    ensure_purchase_tool_supported,
    execute_purchase_tool,
)

router = APIRouter()


@router.post("/purchases/tools/execute", response_model=ToolExecutionResponse)
def execute_tool(
    payload: ToolExecutionRequest,
    purchase_repository: PurchaseRepository = Depends(get_purchase_repository),
) -> ToolExecutionResponse:
    if not payload.mapping:
        return ToolExecutionResponse(
            success=False,
            tool_name=payload.tool_name,
            error="Le mapping est requis pour executer un tool sur les donnees Achats.",
            source="mapping_required",
        )

    try:
        ensure_purchase_tool_supported(payload.tool_name)
        dataframe = purchase_repository.load_normalized_purchase_dataframe(
            mapping=payload.mapping,
            sheet_name=payload.sheet_name,
        )
        result = execute_purchase_tool(
            tool_name=payload.tool_name,
            df=dataframe,
            parameters=payload.parameters,
        )
    except FileNotFoundError:
        return ToolExecutionResponse(
            success=False,
            tool_name=payload.tool_name,
            error="Le fichier Excel Achats n'est pas encore disponible.",
            source="excel_not_available",
        )
    except UnsupportedPurchaseToolError as error:
        return ToolExecutionResponse(
            success=False,
            tool_name=payload.tool_name,
            error=str(error),
            source="unsupported_tool",
        )
    except MissingRequiredColumnsError as error:
        return ToolExecutionResponse(
            success=False,
            tool_name=payload.tool_name,
            error=str(error),
            missing_columns=error.missing_columns,
            source="missing_columns",
        )
    except ToolParameterValidationError as error:
        return ToolExecutionResponse(
            success=False,
            tool_name=payload.tool_name,
            error=str(error),
            source="invalid_parameters",
        )
    except MappingValidationError as error:
        return ToolExecutionResponse(
            success=False,
            tool_name=payload.tool_name,
            error="Le mapping fourni ne correspond pas aux colonnes du fichier.",
            missing_columns=error.validation.missing_raw_columns,
            source="invalid_mapping",
        )
    except ValueError as error:
        return ToolExecutionResponse(
            success=False,
            tool_name=payload.tool_name,
            error=str(error),
            source="data_source_error",
        )

    return ToolExecutionResponse(
        success=True,
        tool_name=payload.tool_name,
        result=result,
        source="excel",
    )
