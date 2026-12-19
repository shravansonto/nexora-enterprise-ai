from app.services.foundry_service import FoundryService


def test_hr_agent():
    service = FoundryService()

    try:
        answer = service.ask(
            "How many annual paid leaves are available?"
        )

        print("\nHR Assistant response:")
        print(answer)

        assert answer is not None
        assert len(answer.strip()) > 0

    finally:
        service.close()


if __name__ == "__main__":
    test_hr_agent()