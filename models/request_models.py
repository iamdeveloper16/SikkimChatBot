from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    """
    Pydantic model representing the incoming chat request from a user.
    Uses Field to add validation and provide self-documenting API schemas.
    """
    message: str = Field(..., description="The user's message/question about Sikkim tourism.", min_length=1)
