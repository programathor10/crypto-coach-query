from fastapi import APIRouter

from app.schemas.query import UserQuery
from app.schemas.response import IntentResponse

router = APIRouter(
    prefix="/api/v1",
    tags=["crypto-coach"],
)


@router.post("/query", response_model=IntentResponse)
async def handle_query(payload: UserQuery) -> IntentResponse:
    """
    Endpoint principal. Por ahora responde algo dummy,
    solo para cerrar el día 13.
    """
    return IntentResponse(
        intent="unknown",
        entities={},
        data={},
        answer_text=f"Todavía estoy aprendiendo sobre tu pregunta: '{payload.question}'.",
    )
