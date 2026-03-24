import requests
import json
import os
from services.logger import setup_logger

logger = setup_logger(__name__)

class WhatsAppClient:
    def __init__(self):
        self.access_token = os.getenv('WHATSAPP_ACCESS_TOKEN')
        self.phone_number_id = os.getenv('WHATSAPP_PHONE_NUMBER_ID')
        self.api_version = 'v17.0'
        self.base_url = f"https://graph.facebook.com/{self.api_version}/{self.phone_number_id}/messages"

    def send_text_message(self, to_phone_number, text_message):
        if not self.access_token or not self.phone_number_id:
            logger.error("WhatsApp credentials not configured")
            return False

        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }

        # WhatsApp limit is 4096. We split if it exceeds 4000
        MAX_LEN = 4000
        messages = [text_message[i:i+MAX_LEN] for i in range(0, len(text_message), MAX_LEN)]

        success = True
        for msg in messages:
            payload = {
                "messaging_product": "whatsapp",
                "recipient_type": "individual",
                "to": to_phone_number,
                "type": "text",
                "text": {
                    "preview_url": False,
                    "body": msg
                }
            }

            try:
                response = requests.post(self.base_url, headers=headers, json=payload, timeout=10)
                if response.status_code not in [200, 201]:
                    logger.error(f"Failed to send message: {response.text}")
                    success = False
                else:
                    logger.info(f"Message sent to {to_phone_number}")
            except Exception as e:
                logger.error(f"Error sending WhatsApp message: {e}")
                success = False

        return success
