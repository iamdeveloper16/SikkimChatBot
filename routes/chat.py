from fastapi import APIRouter, HTTPException, status
import logging
from models.request_models import ChatRequest
from models.response_models import ChatResponse
from services.chat_service import generate_reply

# Initialize router for chat endpoints. 
# We maintain a clean REST schema as per requirements.
router = APIRouter(tags=["Chat"])
logger = logging.getLogger(__name__)

@router.post(
    "/chat", 
    response_model=ChatResponse, 
    status_code=status.HTTP_200_OK,
    summary="Get Chatbot Response",
    description="Send a message to the Sikkim Tourism chatbot and receive a categorized response."
)
async def chat_endpoint(request: ChatRequest):
    """
    REST API endpoint to handle user interactions with the chatbot.
    
    - **message**: User's question as a string.
    """
    # Guard clause for purely whitespace strings (Pydantic min_length=1 handles empty strings, 
    # but strip() handles strings that are just spaces).
    if not request.message.strip():
        logger.warning("Received a message with only whitespace.")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Message cannot be empty or only spaces."
        )
    
    # Log the incoming message (truncated to 50 chars to avoid log spam)
    logger.info(f"Received API request for chat: {request.message[:50]}...")
    
    try:
        # Delegate logic to the isolated service layer for modularity 
        # and reusability (SRP - Single Responsibility Principle)
        reply = generate_reply(request.message)
        
        # Return properly typed Pydantic response
        return ChatResponse(reply=reply)
        
    except Exception as e:
        logger.error(f"Internal server error in chat endpoint: {str(e)}")
        # Return a 500 status code for unexpected backend errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail="Failed to generate a response due to an internal server error."
        )
