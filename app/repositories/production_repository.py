from pathlib import Path

from app.core.config import get_settings
from app.repositories.base_repository import BaseRepository


class ProductionRepository(BaseRepository):
    def __init__(
        self,
        csv_file_path: Path | None = None,
        mapping_file_path: Path | None = None,
    ) -> None:
        settings = get_settings()
        super().__init__(
            source_file_path=csv_file_path or settings.production_csv_path,
            mapping_file_path=mapping_file_path
            or Path("config/mappings/production_mapping.validated.json"),
        )
