import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Config(BaseSettings):
    base_url: str = "https://practicetestautomation.com/practice-test-table/"
    baseurllogin:str = "https://practicetestautomation.com/practice-test-login/"
    #browser: str
    PTA_USERNAME: str
    PTA_PASSWORD: str
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        extra="ignore"
    )