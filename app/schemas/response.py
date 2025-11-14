from typing import Any, Dict
from pydantic import BaseModel


class IntentResponse(BaseModel):
    """Respuesta estructurada de la API."""
    intent: str
    entities: Dict[str, Any] = {}
    data: Dict[str, Any] = {}
    answer_text: str
