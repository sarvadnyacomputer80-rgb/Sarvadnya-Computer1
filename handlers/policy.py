from data.policies import POLICIES
from bot.prompts import get_system_prompt

def handle_policy(message, language, ai_client):
    context = ""
    for k, v in POLICIES.items():
        context += f"{k.title()} Policy: {v}\n\n"
        
    system_prompt = get_system_prompt('policy_query', language, context)
    ai_response = ai_client.generate_response(system_prompt, message)
    
    if ai_response:
        return ai_response
        
    fallback = (
        "📋 *Sarvadnya Computer Policies*\n\n"
        "- *Return/Replacement*: 7-day replacement for manufacturing defects, wrong product received, or dead on arrival.\n"
        "- *Warranty*: New products come with OEM warranty. Refurbished products include 6 months Sarvadnya warranty.\n"
        "- *Payment*: 10% advance required online. Remaining is paid as Cash on Delivery.\n\n"
        "Read detailed policies on our website: sarvadnyacomputer.in/policies"
    )
    return fallback
