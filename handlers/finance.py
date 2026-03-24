from data.finance import FINANCE_INFO
from bot.prompts import get_system_prompt

def handle_finance(message, language, ai_client):
    context = str(FINANCE_INFO)
    system_prompt = get_system_prompt('finance_emi', language, context)
    ai_response = ai_client.generate_response(system_prompt, message)
    
    if ai_response:
        return ai_response
        
    fallback = (
        "💳 *Finance & EMI Options*\n\n"
        "We offer easy EMI options through:\n"
        "- *Bajaj Finance*\n"
        "- *IDFC Finance*\n\n"
        "Standard Payment Terms:\n"
        "- 10% advance online (UPI/Card/NetBanking) is mandatory\n"
        "- Rest payable on delivery (COD)\n\n"
        "Please bring Aadhar, PAN, and Bank details for quick EMI approval at any branch!"
    )
    return fallback
