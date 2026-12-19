
from datetime import datetime, timezone
from uuid import uuid4

from app.services.cosmos_service import CosmosService


def test_save_conversation():
    service = CosmosService()

    try:
        document = {
            "id": str(uuid4()),
            "employee_id": "EMP101",
            "conversation_id": "conv_test_001",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
        }

        saved_document = service.save_conversation(document)

        print("Document inserted successfully!")
        print(saved_document)

        assert saved_document["employee_id"] == "EMP101"

    finally:
        service.close()


if __name__ == "__main__":
    test_save_conversation()
