from pathlib import Path

from app.core.config import get_settings
from app.repositories.base_repository import BaseRepository


class StockRepository(BaseRepository):
    def __init__(
        self,
        csv_file_path: Path | None = None,
        mapping_file_path: Path | None = None,
    ) -> None:
        settings = get_settings()
        super().__init__(
            source_file_path=csv_file_path or settings.stock_on_hand_csv_path,
            mapping_file_path=mapping_file_path
            or Path("config/mappings/stock_on_hand_mapping.validated.json"),
        )
