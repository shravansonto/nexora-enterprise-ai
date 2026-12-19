from azure.cosmos import CosmosClient
from azure.identity import DefaultAzureCredential

from app.config import settings


class CosmosService:

    def __init__(self):
        self.credential = DefaultAzureCredential()

        self.client = CosmosClient(
            url=settings.COSMOS_ENDPOINT,
            credential=self.credential,
        )

        self.database = self.client.get_database_client(
            settings.COSMOS_DATABASE_NAME
        )

        self.container = self.database.get_container_client(
            settings.COSMOS_CONTAINER_NAME
        )

    def save_conversation(self, document: dict):
        return self.container.upsert_item(body=document)

    def get_conversation(self, employee_id: str, conversation_id: str):
        return self.container.read_item(
            item=conversation_id,
            partition_key=employee_id,
        )

    def close(self):
        self.client.close()
        self.credential.close()