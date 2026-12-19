
from app.services.foundry_service import FoundryService


def test_hr_agent_stream():
    service = FoundryService()

    try:
        question = "How many annual paid leaves are available?"

        print("\nHR Assistant response:\n")

        for chunk in service.ask_stream(question):
            print(chunk, end="", flush=True)

        print("\n")

    finally:
        service.close()


if __name__ == "__main__":
    test_hr_agent_stream()
