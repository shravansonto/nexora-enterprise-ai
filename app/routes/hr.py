
import json
import logging
from datetime import datetime, timezone

from azure.cosmos.exceptions import CosmosResourceNotFoundError
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from app.schemas.hr import HRQuestion, HRAnswer
from app.services.foundry_service import FoundryService
from app.services.cosmos_service import CosmosService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/hr", tags=["HR"])


def get_or_create_conversation(
    employee_id: str,
    conversation_id: str | None,
    cosmos_service: CosmosService,
    foundry_service: FoundryService,
) -> str:

    if conversation_id:
        try:
            cosmos_service.get_conversation(
                employee_id=employee_id,
                conversation_id=conversation_id,
            )
            return conversation_id

        except CosmosResourceNotFoundError:
            raise HTTPException(
                status_code=404,
                detail="Conversation not found for this employee",
            )

    # Create a new Foundry conversation
    new_conversation_id = foundry_service.get_conversation_id()

    now = datetime.now(timezone.utc).isoformat()

    document = {
        "id": new_conversation_id,
        "employee_id": employee_id,
        "conversation_id": new_conversation_id,
        "created_at": now,
        "updated_at": now,
    }

    cosmos_service.save_conversation(document)

    return new_conversation_id


@router.post("/ask", response_model=HRAnswer)
def ask_hr(request: HRQuestion):

    foundry_service = FoundryService()
    cosmos_service = CosmosService()

    try:
        conversation_id = get_or_create_conversation(
            employee_id=request.employee_id,
            conversation_id=request.conversation_id,
            cosmos_service=cosmos_service,
            foundry_service=foundry_service,
        )

        result = foundry_service.ask_with_history(
            question=request.question,
            conversation_id=conversation_id,
        )

        return HRAnswer(**result)

    except HTTPException:
        raise

    except Exception as exc:
        logger.exception("HR assistant request failed")
        raise HTTPException(
            status_code=502,
            detail="HR assistant request failed",
        ) from exc

    finally:
        cosmos_service.close()
        foundry_service.close()


@router.post("/ask/stream")
def ask_hr_stream(request: HRQuestion):

    def generate():

        foundry_service = FoundryService()
        cosmos_service = CosmosService()

        try:
            conversation_id = get_or_create_conversation(
                employee_id=request.employee_id,
                conversation_id=request.conversation_id,
                cosmos_service=cosmos_service,
                foundry_service=foundry_service,
            )

            conversation_id, stream = (
                foundry_service.ask_stream_with_history(
                    question=request.question,
                    conversation_id=conversation_id,
                )
            )

            yield (
                "event: conversation\n"
                f"data: {json.dumps({'conversation_id': conversation_id})}\n\n"
            )

            for event in stream:
                if event.type == "response.output_text.delta":
                    yield (
                        f"data: {json.dumps({'content': event.delta})}\n\n"
                    )

            yield "event: done\ndata: {}\n\n"

        except Exception:
            logger.exception("HR streaming request failed")

            yield (
                "event: error\n"
                'data: {"message":"HR assistant request failed"}\n\n'
            )

        finally:
            cosmos_service.close()
            foundry_service.close()

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        },
    )
