from pathlib import Path

import pandas as pd

from app.core.config import get_settings
from app.repositories.base_repository import BaseRepository


class SalesRepository(BaseRepository):
    def __init__(self, csv_file_path: Path | None = None) -> None:
        settings = get_settings()

        sales_mapping_path = (
            Path(__file__).resolve().parents[2]
            / "config"
            / "mappings"
            / "sales_mapping.validated.json"
        )

        super().__init__(
            source_file_path=csv_file_path or settings.vente_csv_path,
            mapping_file_path=sales_mapping_path,
        )

    def load_normalized_dataframe(
        self,
        mapping: dict[str, str] | None = None,
    ) -> pd.DataFrame:
        return super().load_normalized_dataframe(mapping=mapping)