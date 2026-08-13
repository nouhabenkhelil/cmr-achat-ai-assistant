import pandas as pd

from app.schemas.data_normalization_schema import (
    ColumnMappingValidationResponse,
    NormalizedDataProfileResponse,
)
from app.services.column_mapping_service import (
    LOGICAL_COLUMN_CANDIDATES,
    analyze_feature_availability,
)


class MappingValidationError(ValueError):
    def __init__(self, validation: ColumnMappingValidationResponse) -> None:
        self.validation = validation
        super().__init__("Le mapping des colonnes est invalide.")


def validate_mapping_against_columns(
    raw_columns: list[str],
    mapping: dict[str, str],
) -> ColumnMappingValidationResponse:
    raw_column_set = set(raw_columns)
    allowed_logical_columns = {column.name for column in LOGICAL_COLUMN_CANDIDATES}
    valid_mappings: dict[str, str] = {}
    missing_raw_columns: list[str] = []
    unknown_logical_columns: list[str] = []
    empty_logical_columns: list[str] = []
    empty_raw_columns: list[str] = []
    errors: list[str] = []

    for logical_column, raw_column in mapping.items():
        logical_column_value = logical_column.strip()
        raw_column_value = raw_column.strip()

        if not logical_column_value:
            empty_logical_columns.append(logical_column)
            errors.append("Une colonne logique du mapping est vide.")
            continue

        if not raw_column_value:
            empty_raw_columns.append(logical_column_value)
            errors.append(f"La colonne reelle mappee a '{logical_column_value}' est vide.")
            continue

        if logical_column_value not in allowed_logical_columns:
            unknown_logical_columns.append(logical_column_value)
            errors.append(f"Colonne logique inconnue: {logical_column_value}.")
            continue

        if raw_column_value not in raw_column_set:
            missing_raw_columns.append(raw_column_value)
            errors.append(f"Colonne reelle introuvable: {raw_column_value}.")
            continue

        valid_mappings[logical_column_value] = raw_column_value

    return ColumnMappingValidationResponse(
        is_valid=not errors,
        valid_mappings=valid_mappings,
        missing_raw_columns=sorted(set(missing_raw_columns)),
        unknown_logical_columns=sorted(set(unknown_logical_columns)),
        empty_logical_columns=empty_logical_columns,
        empty_raw_columns=empty_raw_columns,
        errors=errors,
    )


def normalize_dataframe_columns(df: pd.DataFrame, mapping: dict[str, str]) -> pd.DataFrame:
    raw_columns = [str(column) for column in df.columns]
    validation = validate_mapping_against_columns(raw_columns=raw_columns, mapping=mapping)
    if not validation.is_valid:
        raise MappingValidationError(validation)

    raw_columns_to_select = list(validation.valid_mappings.values())
    rename_mapping = {
        raw_column: logical_column
        for logical_column, raw_column in validation.valid_mappings.items()
    }

    return df.loc[:, raw_columns_to_select].rename(columns=rename_mapping).copy()


def build_normalized_data_profile(
    df: pd.DataFrame,
    mapping: dict[str, str],
) -> NormalizedDataProfileResponse:
    normalized_df = normalize_dataframe_columns(df=df, mapping=mapping)
    normalized_columns = [str(column) for column in normalized_df.columns]
    dtypes = {str(column): str(dtype) for column, dtype in normalized_df.dtypes.items()}
    missing_values = {
        str(column): int(count) for column, count in normalized_df.isna().sum().items()
    }
    feature_analysis = analyze_feature_availability(normalized_columns)

    return NormalizedDataProfileResponse(
        file_exists=True,
        status="available",
        message="Profil normalise construit sans exposition des lignes.",
        row_count=int(len(normalized_df.index)),
        column_count=int(len(normalized_df.columns)),
        normalized_columns=normalized_columns,
        dtypes=dtypes,
        missing_values_by_column=missing_values,
        duplicate_row_count=int(normalized_df.duplicated().sum()),
        available_logical_columns=normalized_columns,
        possible_features=[
            feature.feature_name for feature in feature_analysis.features if feature.is_available
        ],
        unavailable_features=[
            feature.feature_name
            for feature in feature_analysis.features
            if not feature.is_available
        ],
    )
