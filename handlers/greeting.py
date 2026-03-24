from data.business import BUSINESS_INFO

def handle_greeting(message, language, ai_client):
    # For greeting, we just send a hardcoded welcome menu, no need to waste AI tokens if not needed.
    # We can detect if the language implies we should send Hindi/Marathi greetings.
    # The requirement explicitly said:
    # "When user says hi/hello, show welcome menu: ... "
    # We'll just hardcode it as requested to be fast.
    
    # Optional: We could use AI to translate this menu naturally, but hardcoding guarantees speed.
    fallback = (
        "👋 Welcome to *Sarvadnya Computer*!\n"
        "_Trusted Technology Partner_ 🖥️\n\n"
        "How can I help you today?\n\n"
        "1️⃣ 💻 Browse Laptops & Computers\n"
        "2️⃣ 💰 Check Prices\n"
        "3️⃣ 📍 Find Nearest Branch\n"
        "4️⃣ 💳 EMI / Finance Options\n"
        "5️⃣ 🔧 Repair & Service\n"
        "6️⃣ 📦 Order Help\n"
        "7️⃣ 📋 Return & Policies\n\n"
        "Or just type your question! 😊\n\n"
        "🌐 Website: sarvadnyacomputer.in\n"
        "📞 Call: 738 738 8753"
    )
    return fallback
