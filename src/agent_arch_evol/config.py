"""Application settings and runtime paths."""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[2]
TMP_DIR = ROOT_DIR / "tmp"
DATA_DIR = ROOT_DIR / "data"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    deepseek_api_key: str | None = None
    agno_default_model: str = "deepseek-v4-flash"
    tmp_dir: Path = TMP_DIR
    data_dir: Path = DATA_DIR
    memory_db_path: Path = TMP_DIR / "memory.db"
    sessions_db_path: Path = TMP_DIR / "sessions.db"
    agno_db_path: Path = TMP_DIR / "agno.db"
    lancedb_uri: Path = TMP_DIR / "lancedb"


def get_settings() -> Settings:
    settings = Settings()
    settings.tmp_dir.mkdir(parents=True, exist_ok=True)
    settings.data_dir.mkdir(parents=True, exist_ok=True)
    return settings
