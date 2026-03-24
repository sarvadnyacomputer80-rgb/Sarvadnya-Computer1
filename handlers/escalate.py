from services.logger import setup_logger
from bot.prompts import get_system_prompt

logger = setup_logger(__name__)

def handle_escalate(message, language, ai_client):
    # Log the escalation as requested
    logger.warning(f"ESCALATION TRIGGERED: Customer message: {message}")
    
    context = (
        "Escalation process: Empathize with the customer's frustration or problem. "
        "Ask them to provide their Name, Email, and Phone Number so our senior team can investigate. "
        "Provide our direct contact number: 738 738 8753 for immediate assistance. "
        "Apologize for any inconvenience."
    )
    
    system_prompt = get_system_prompt('general', language, context)
    ai_response = ai_client.generate_response(system_prompt, message)
    
    if ai_response:
        return ai_response
        
    fallback = (
        "We are truly sorry that you are facing an issue. 😔\n\n"
        "To help us resolve this immediately, please provide your:\n"
        "- Full Name\n"
        "- Phone Number\n"
        "- Order Date/Number (if any)\n\n"
        "Alternatively, please call our senior support team directly at *738 738 8753* 📞 so we can assist you right away."
    )
    return fallback
