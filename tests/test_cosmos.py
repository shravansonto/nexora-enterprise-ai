
from app.services.cosmos_service import CosmosService


def test_cosmos_connection():
    service = CosmosService()

    try:
        properties = service.database.read()
        print("Connected to Cosmos DB successfully!")
        print("Database:", properties["id"])

        assert properties["id"] == "nexora-enterprise-db"

    finally:
        service.close()


if __name__ == "__main__":
    test_cosmos_connection()
