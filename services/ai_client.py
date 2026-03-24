import google.generativeai as genai
from openai import OpenAI
import os
import threading
from services.logger import setup_logger

logger = setup_logger(__name__)

class AIClient:
    def __init__(self):
        # 5 Gemini keys
        self.gemini_keys = [
            os.getenv('GEMINI_API_KEY_1'),
            os.getenv('GEMINI_API_KEY_2'),
            os.getenv('GEMINI_API_KEY_3'),
            os.getenv('GEMINI_API_KEY_4'),
            os.getenv('GEMINI_API_KEY_5'),
        ]
        self.gemini_keys = [k for k in self.gemini_keys if k]
        self.current_gemini_index = 0
        self.lock = threading.Lock()

        # DeepSeek backup (6th - paid)
        self.deepseek_key = os.getenv('DEEPSEEK_API_KEY')
        self.deepseek_client = None
        if self.deepseek_key:
            self.deepseek_client = OpenAI(
                api_key=self.deepseek_key,
                base_url="https://api.deepseek.com"
            )

    def get_next_gemini_key(self):
        with self.lock:
            if not self.gemini_keys:
                return None
            key = self.gemini_keys[self.current_gemini_index]
            self.current_gemini_index = (self.current_gemini_index + 1) % len(self.gemini_keys)
            return key

    def generate_response(self, system_prompt, user_message):
        # STEP 1: Try all 5 Gemini keys
        if self.gemini_keys:
            for attempt in range(len(self.gemini_keys)):
                api_key = self.get_next_gemini_key()
                if not api_key:
                    continue
                try:
                    genai.configure(api_key=api_key)
                    model = genai.GenerativeModel(
                        model_name='gemini-1.5-flash',
                        generation_config={
                            'temperature': 0.7,
                            'max_output_tokens': 500,
                            'top_p': 0.9,
                        }
                    )
                    full_prompt = f"{system_prompt}\n\nCustomer message: \"{user_message}\"\n\nGenerate a helpful, friendly response:"
                    response = model.generate_content(full_prompt)
                    text = response.text.strip()
                    if text:
                        logger.info(f"Gemini key {attempt + 1} succeeded")
                        return text
                except Exception as e:
                    logger.warning(f"Gemini key {attempt + 1} failed: {str(e)[:100]}")
                    continue

        # STEP 2: All Gemini failed -> Try DeepSeek (6th backup)
        if self.deepseek_client:
            try:
                logger.info("All Gemini keys failed. Trying DeepSeek backup...")
                response = self.deepseek_client.chat.completions.create(
                    model="deepseek-chat",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_message}
                    ],
                    max_tokens=500,
                    temperature=0.7,
                )
                text = response.choices[0].message.content.strip()
                if text:
                    logger.info("DeepSeek backup succeeded")
                    return text
            except Exception as e:
                logger.error(f"DeepSeek backup also failed: {str(e)[:100]}")

        # STEP 3: Everything failed -> return None (handler will use fallback)
        logger.error("ALL AI providers failed")
        return None
