from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = Field(default="CMR Achat AI Assistant")
    app_env: str = Field(default="development")
    app_version: str = Field(default="0.1.0")
    data_source_type: str = Field(default="excel")
    excel_file_path: Path = Field(default=Path("data/raw/achats.xlsx"))
    achat_csv_path: Path = Field(default=Path("data/raw/Achat Stagiaires.csv"))
    vente_csv_path: Path = Field(default=Path("data/raw/sales stagiaire.csv"))
    stock_csv_path: Path = Field(default=Path("data/raw/Stock Stagiaires.csv"))
    production_csv_path: Path = Field(default=Path("data/raw/Production Stagaires.csv"))
    stock_on_hand_csv_path: Path = Field(default=Path("data/raw/Stock On Hand.csv"))
    log_level: str = Field(default="INFO")
    log_file_path: Path = Field(default=Path("logs/app.log"))

    @property
    def csv_file_paths(self) -> list[Path]:
        return [
            self.achat_csv_path,
            self.vente_csv_path,
            self.stock_csv_path,
            self.production_csv_path,
            self.stock_on_hand_csv_path,
        ]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
