from data.branches import BRANCHES
from bot.prompts import get_system_prompt

def handle_branch(message, language, ai_client):
    context = ""
    for b in BRANCHES:
        context += f"City: {b['city']}\nAddress: {b['address']}\nContact: {b['contact']} ({b['phone']})\n\n"
        
    system_prompt = get_system_prompt('branch_info', language, context)
    ai_response = ai_client.generate_response(system_prompt, message)
    
    if ai_response:
        return ai_response
        
    fallback = (
        "📍 *Sarvadnya Computer Branches:*\n\n"
        "1. *Chalisgaon (Main)*: 2nd Floor, Gayatri Complex, Near Bus Stand. (📞 73873 88753)\n"
        "2. *Nashik*: Ashok Stambh. (📞 72765 07423)\n"
        "3. *Jalgaon*: Ramanand Nagar Road. (📞 99708 39054)\n"
        "4. *Pune*: Newale Wasti. (📞 93099 74660)\n"
        "And locations in Shirpur, Pandharkawada, Sambhajinagar, and Nandurbar.\n\n"
        "🌐 Check sarvadnyacomputer.in for all details!"
    )
    return fallback
