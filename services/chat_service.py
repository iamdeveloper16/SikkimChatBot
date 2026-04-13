import logging
import re
from data.knowledge_base import KNOWLEDGE_BASE, FALLBACK_RESPONSE

# Configure basic logging for the service layer
logger = logging.getLogger(__name__)

def generate_reply(user_message: str) -> str:
    """
    Process the user's message and return an appropriate response based on the knowledge base.
    This function implements intent-based matching using simple keyword intersections.
    
    Args:
        user_message (str): The raw input message from the user.
        
    Returns:
        str: The chatbot's reply.
    """
    try:
        # Preprocessing: Convert to lowercase to make matching case-insensitive
        message_cleaned = user_message.lower().strip()
        
        # Remove common punctuation for better matching
        # (e.g., "gangtok?" becomes "gangtok")
        message_cleaned = re.sub(r'[^\w\s]', '', message_cleaned)
        
        logger.info(f"Processing query: {message_cleaned}")

        # Intent matching logic:
        # We will iterate through categories and count matched keywords.
        # The category with the highest keyword match gets selected.
        best_match_category = None
        max_matches = 0
        
        # We tokenize the user message into words for word-level matching
        user_words = set(message_cleaned.split())
        
        for category, data in KNOWLEDGE_BASE.items():
            keywords = data.get("keywords", [])
            matches = 0
            
            for keyword in keywords:
                # If the keyword is a phrase (e.g., "best time")
                if " " in keyword:
                    if keyword in message_cleaned:
                        matches += 2 # Give higher weight to phrase matches
                else:
                    # Single word keywords match against the tokenized words
                    if keyword in user_words:
                        matches += 1
            
            if matches > max_matches:
                max_matches = matches
                best_match_category = category
        
        # If we found a matching category with at least 1 keyword match
        if best_match_category:
            logger.info(f"Matched category: {best_match_category} (score: {max_matches})")
            return KNOWLEDGE_BASE[best_match_category]["response"]
        
        # If no match is found, return the predefined fallback response
        logger.warning("No category matched. Using fallback response.")
        return FALLBACK_RESPONSE

    except Exception as e:
        # Log the exact error for debugging
        logger.error(f"Error while generating reply: {str(e)}")
        # In a generic exception, return a safe message
        return "Oops! Something went wrong while processing your request. Please try again."
