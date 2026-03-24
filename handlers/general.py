from data.business import BUSINESS_INFO
from bot.prompts import get_system_prompt

def handle_general(message, language, ai_client):
    context = ""
    for k, v in BUSINESS_INFO.items():
        if isinstance(v, list):
            v_str = ", ".join(v)
            context += f"{k.title()}: {v_str}\n"
        else:
            context += f"{k.title()}: {v}\n"
            
    system_prompt = get_system_prompt('general', language, context)
    ai_response = ai_client.generate_response(system_prompt, message)
    
    if ai_response:
        return ai_response
        
    fallback = (
        "I'm here to help with your Sarvadnya Computer inquiries! 😊\n\n"
        "You can ask me about:\n"
        "- Laptops and Desktops\n"
        "- Repair Services & Upgrades\n"
        "- Store Locations\n"
        "- EMI Options\n\n"
        "Or visit our website: *sarvadnyacomputer.in* to lean more!\n"
        "Call us anytime: 738 738 8753 📞"
    )
    return fallback
