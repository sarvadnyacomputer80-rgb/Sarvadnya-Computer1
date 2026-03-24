from flask import Flask, request, jsonify
from config import Config
from services.logger import setup_logger
from services.whatsapp import WhatsAppClient
from services.ai_client import AIClient
from services.sheets import SheetsClient
from bot.handler import process_message
import os
import threading

logger = setup_logger(__name__)

app = Flask(__name__)

# Initialize services
whatsapp_client = WhatsAppClient()
ai_client = AIClient()
sheets_client = SheetsClient()

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

@app.route('/webhook', methods=['GET'])
def verify_webhook():
    """
    Required for WhatsApp webhook verification
    """
    mode = request.args.get('hub.mode')
    token = request.args.get('hub.verify_token')
    challenge = request.args.get('hub.challenge')

    if mode and token:
        if mode == 'subscribe' and token == Config.WHATSAPP_VERIFY_TOKEN:
            logger.info("Webhook verified successfully!")
            return challenge, 200
        else:
            logger.error("Webhook verification failed: token mismatch")
            return "Forbidden", 403
    
    return "Verification request missing parameters", 400

@app.route('/webhook', methods=['POST'])
def webhook_event():
    """
    Main webhook to receive messages
    """
    try:
        data = request.get_json()
        if not data:
            return jsonify({"status": "no data"}), 400

        # Optional: Print raw data for debugging
        # logger.info(f"Received webhook: {data}")

        entries = data.get('entry', [])
        for entry in entries:
            changes = entry.get('changes', [])
            for change in changes:
                value = change.get('value', {})
                if 'messages' in value:
                    for message in value['messages']:
                        # Extract sender and message text
                        sender_phone = message.get('from')
                        msg_type = message.get('type')
                        
                        if msg_type == 'text':
                            text_body = message.get('text', {}).get('body', '').strip()
                            logger.info(f"Received text from {sender_phone}: {text_body}")
                            
                            # Process message asynchronously or directly here
                            # Given the SLA < 5s rule, thread it to avoid blocking webhook timeout
                            threading.Thread(
                                target=process_and_reply, 
                                args=(sender_phone, text_body)
                            ).start()
                            
                        else:
                            logger.info(f"Received non-text message type: {msg_type}")
                            whatsapp_client.send_text_message(sender_phone, "I understand text only. Please type your queries! 😊")

        return jsonify({"status": "success"}), 200

    except Exception as e:
        logger.error(f"Error handling webhook: {e}")
        return jsonify({"status": "error"}), 500

def process_and_reply(sender_phone, text_body):
    try:
        reply_text = process_message(text_body, sheets_client, ai_client)
    except Exception as e:
        logger.error(f"Error processing message from {sender_phone}: {e}")
        reply_text = "Sorry, I am having trouble processing your request right now. 😔 Please try again later or call 738 738 8753."
        
    whatsapp_client.send_text_message(sender_phone, reply_text)

if __name__ == '__main__':
    port = Config.PORT
    app.run(host='0.0.0.0', port=port)
