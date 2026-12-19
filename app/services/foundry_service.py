
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from app.config import settings


class FoundryService:

    def __init__(self):
        self.credential = DefaultAzureCredential()

        self.project_client = AIProjectClient(
            endpoint=settings.FOUNDRY_PROJECT_ENDPOINT,
            credential=self.credential,
            allow_preview=True,
        )

        self.openai_client = self.project_client.get_openai_client(
            agent_name=settings.FOUNDRY_AGENT_NAME
        )

    def ask(self, question: str) -> str:
        conversation = self.openai_client.conversations.create()

        response = self.openai_client.responses.create(
            conversation=conversation.id,
            input=question,
        )

        return response.output_text

    def close(self):
        self.project_client.close()
        self.credential.close()

    def ask_stream(self, question: str):
        conversation = self.openai_client.conversations.create()

        stream = self.openai_client.responses.create(
            conversation=conversation.id,
            input=question,
            stream=True,
        )

        for event in stream:
            if event.type == "response.output_text.delta":
                yield event.delta

    def get_conversation_id(self, conversation_id: str | None = None) -> str:
        if conversation_id:
            return conversation_id

        conversation = self.openai_client.conversations.create()
        return conversation.id

    def ask_with_history(
        self,
        question: str,
        conversation_id: str | None = None,
    ) -> dict:

        conversation_id = self.get_conversation_id(conversation_id)

        response = self.openai_client.responses.create(
            conversation=conversation_id,
            input=question,
        )

        return {
            "answer": response.output_text,
            "conversation_id": conversation_id,
        }

    def ask_stream_with_history(
        self,
        question: str,
        conversation_id: str | None = None,
    ):

        conversation_id = self.get_conversation_id(conversation_id)

        stream = self.openai_client.responses.create(
            conversation=conversation_id,
            input=question,
            stream=True,
        )

        return conversation_id, stream
