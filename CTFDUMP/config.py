import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    base_url: str
    token: str

    @classmethod
    def from_env(cls) -> "Config":
        base_url = os.getenv("BASE_URL", "").rstrip("/")
        token = os.getenv("TOKEN", "")
        errors = []
        if not base_url:
            errors.append("BASE_URL is not set")
        if not token:
            errors.append("TOKEN is not set")
        if errors:
            raise ValueError("Missing required environment variables: " + ", ".join(errors))
        return cls(base_url=base_url, token=token)