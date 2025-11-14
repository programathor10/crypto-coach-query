from pydantic import BaseModel


class UserQuery(BaseModel):
    """Entrada principal de la API: una pregunta en texto libre."""
    question: str
