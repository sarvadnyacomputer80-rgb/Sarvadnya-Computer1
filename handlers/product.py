from bot.intent import extract_entities
from bot.prompts import get_system_prompt
import traceback
from services.logger import setup_logger

logger = setup_logger(__name__)

def handle_product(message, language, sheets_client, ai_client):
    entities = extract_entities(message)
    
    brand = entities.get('brand')
    category = entities.get('category')
    max_price = entities.get('max_price')
    search_text = entities.get('search_text')
    
    try:
        products = sheets_client.search_products(
            brand=brand, 
            category=category, 
            max_price=max_price, 
            search_text=search_text, 
            limit=5
        )
    except Exception as e:
        logger.error(f"Error searching products via sheets: {e}")
        products = []
    
    fallback = (
        "Hello! 👋 We have a wide range of laptops available.\n"
        "Please visit our website: sarvadnyacomputer.in to browse the latest stock.\n"
        "We carry Dell, HP, Lenovo, Apple, and more!"
    )

    if not products:
        context = 'no_products'
    else:
        context = []
        for p in products:
            context.append(
                f"Name: {p['name']}, Price: Rs.{p['price']}, Processor: {p['processor']}, "
                f"RAM: {p['ram']}, Storage: {p['storage']}, Display: {p['display_size']}, "
                f"Condition: {p['condition']}, Warranty: {p['warranty']}, Stock: {'Yes' if p['in_stock'] else 'No'}"
            )
        context = "\n".join(context)

    system_prompt = get_system_prompt('product_search', language, context)
    
    ai_response = ai_client.generate_response(system_prompt, message)
    
    if ai_response:
        return ai_response
    else:
        if products:
            # Format fallback listing
            msg = "Here are some options we found:\n\n"
            for p in products:
                msg += (
                    f"*{p['name']}* — ₹{p['price']}\n"
                    f"📌 {p['processor']} | {p['ram']} RAM | {p['storage']} | {p['display_size']}\n"
                    f"🏷️ {p['condition'].title()} | 🔒 {p['warranty']} Warranty\n"
                    f"💰 Advance: ₹{int(p['price']*0.1)} | Remaining COD: ₹{int(p['price']*0.9)}\n\n"
                )
            return msg.strip()
        else:
            return fallback
