import re

def detect_language(message):
    message_lower = message.lower()
    
    # Simple heuristic-based language detection
    marathi_keywords = ['ahe', 'kasa', 'kay', 'kiti', 'kute', 'kuthe', 'dhanyawad', 'namaskar', 'ho', 'nahi', 'mala', 'pahije']
    hindi_keywords = ['hai', 'kya', 'kaise', 'kitna', 'kahan', 'dhanyavad', 'namaste', 'haan', 'nahi', 'mujhe', 'chahiye']
    english_keywords = ['is', 'what', 'how', 'how much', 'where', 'thanks', 'hello', 'yes', 'no', 'want', 'need']
    
    marathi_count = sum(1 for word in marathi_keywords if re.search(r'\b' + word + r'\b', message_lower))
    hindi_count = sum(1 for word in hindi_keywords if re.search(r'\b' + word + r'\b', message_lower))
    english_count = sum(1 for word in english_keywords if re.search(r'\b' + word + r'\b', message_lower))
    
    if marathi_count > hindi_count and marathi_count > english_count:
        return 'Marathi'
    elif hindi_count > marathi_count and hindi_count > english_count:
        return 'Hinglish' # Assuming romanized Hindi (Hinglish)
    elif english_count > hindi_count and english_count > marathi_count:
        return 'English'
    else:
        # Default to Hinglish if unsure, as requested "Reply in detected language (Hinglish for Hindi speakers)"
        # But if completely in English script without clear markers, maybe default English.
        return 'Hinglish'
