from bot.prompts import get_system_prompt

def handle_order(message, language, ai_client):
    # Hardcoded order help context
    context = (
        "Order Help:\n"
        "- Online orders take 7-9 business days to deliver across India via reputed couriers.\n"
        "- A tracking link is sent via WhatsApp/SMS once the product is dispatched.\n"
        "- If you have an order number, you can reply with it or call our support line at 738 738 8753.\n"
        "- 10% advance is required to process any online order, the rest is COD."
    )
    
    system_prompt = get_system_prompt('general', language, context)
    ai_response = ai_client.generate_response(system_prompt, message)
    
    if ai_response:
        return ai_response
        
    fallback = (
        "📦 *Order & Delivery Help*\n\n"
        "Delivery typically takes *7-9 business days* all over India. "
        "Once dispatched, you will receive a tracking link.\n\n"
        "If you need an urgent update on your current order, please call our support team directly at *738 738 8753* 📞. "
        "Make sure to have your order number ready!"
    )
    return fallback
