from data.services_data import SERVICES
from bot.prompts import get_system_prompt

def handle_service(message, language, ai_client):
    context = ""
    for s in SERVICES:
        context += f"Service: {s['name']}\nDescription: {s['desc']}\nPrice: {s['price']}\n\n"
        
    system_prompt = get_system_prompt('service_repair', language, context)
    ai_response = ai_client.generate_response(system_prompt, message)
    
    if ai_response:
        return ai_response
        
    fallback = (
        "🔧 *Sarvadnya Computer Services*\n\n"
        "We offer expert repair and upgrade services:\n"
        "- Laptop & Desktop Repair (from ₹299)\n"
        "- RAM/SSD Upgrades (from ₹1499/₹2499)\n"
        "- Virus Removal & OS Installation\n"
        "- Screen & Battery Replacement\n\n"
        "Bring your device to any of our 8 branches for a quick diagnostic check! 🛠️"
    )
    return fallback
