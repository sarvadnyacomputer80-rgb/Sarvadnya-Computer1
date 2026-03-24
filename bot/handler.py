import os
import sys

# Handlers imported inline to prevent circular imports if needed later
def process_message(message, sheets_client, ai_client):
    from bot.intent import detect_intent
    from bot.language import detect_language
    
    intent = detect_intent(message)
    language = detect_language(message)
    
    if intent == 'greeting' or intent == 'menu':
        from handlers.greeting import handle_greeting
        return handle_greeting(message, language, ai_client)
    elif intent == 'product_search':
        from handlers.product import handle_product
        return handle_product(message, language, sheets_client, ai_client)
    elif intent == 'branch_info':
        from handlers.branch import handle_branch
        return handle_branch(message, language, ai_client)
    elif intent == 'finance_emi':
        from handlers.finance import handle_finance
        return handle_finance(message, language, ai_client)
    elif intent == 'service_repair':
        from handlers.service import handle_service
        return handle_service(message, language, ai_client)
    elif intent == 'order_help':
        from handlers.order import handle_order
        return handle_order(message, language, ai_client)
    elif intent == 'policy_query':
        from handlers.policy import handle_policy
        return handle_policy(message, language, ai_client)
    elif intent == 'escalate':
        from handlers.escalate import handle_escalate
        return handle_escalate(message, language, ai_client)
    else:
        from handlers.general import handle_general
        return handle_general(message, language, ai_client)
