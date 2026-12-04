import os
from pathlib import Path
from pydantic_settings import BaseSettings

class Config(BaseSettings):
    baseurl: str = os.getenv(
    "base_url",
    "https://practicetestautomation.com/practice-test-table/"
)
    baseurllogin:str = os.getenv(
        "base_url",
        "https://practicetestautomation.com/practice-test-login/"
    )
    browser: str | None = os.getenv("browser")
    model_config = {
        "env_file": Path(__file__).with_name(".env")
    }