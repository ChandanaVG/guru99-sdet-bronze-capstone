import os
from dotenv import load_dotenv

load_dotenv()


def get_config(key: str) -> str:
    value = os.getenv(key)
    if not value:
        raise ValueError(f"Missing required setting '{key}' in .env")
    return value
