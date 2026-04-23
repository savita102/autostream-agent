from app.intent import detect_intent
from app.rag import load_knowledge, get_pricing_info
from app.tools import mock_lead_capture
from app.memory import Memory

memory = Memory()
data = load_knowledge()


def run_agent(user_input):
    intent = detect_intent(user_input)
    memory.update("intent", intent)

    # Greeting
    if intent == "greeting":
        return "Hello! How can I help you with AutoStream?"

    # Inquiry → RAG
    if intent == "inquiry":
        return get_pricing_info(data)

    # High Intent → Start Lead Flow
    if intent == "high_intent":
        return "Great! Let's get you started. What's your name?"

    # Lead Collection Flow
    if memory.get("intent") == "high_intent":
        
        if not memory.get("name"):
            memory.update("name", user_input)
            return "Please provide your email."

        elif not memory.get("email"):
            memory.update("email", user_input)
            return "Which platform do you use? (YouTube, Instagram, etc.)"

        elif not memory.get("platform"):
            memory.update("platform", user_input)

            # Call tool
            mock_lead_capture(
                memory.get("name"),
                memory.get("email"),
                memory.get("platform")
            )

            return "🎉 You're all set! Our team will contact you soon."

    return "I'm not sure how to help with that."