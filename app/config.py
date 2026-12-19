
import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    FOUNDRY_PROJECT_ENDPOINT: str = os.getenv(
        "FOUNDRY_PROJECT_ENDPOINT", ""
    )

    FOUNDRY_AGENT_NAME: str = os.getenv(
        "FOUNDRY_AGENT_NAME", ""
    )

    COSMOS_ENDPOINT: str = os.getenv(
        "COSMOS_ENDPOINT", ""
    )

    COSMOS_DATABASE_NAME: str = os.getenv(
        "COSMOS_DATABASE_NAME", "nexora-enterprise-db"
    )

    COSMOS_CONTAINER_NAME: str = os.getenv(
        "COSMOS_CONTAINER_NAME", "conversations"
    )


settings = Settings()
