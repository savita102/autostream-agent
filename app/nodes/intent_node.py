import re

def detect_intent_node(state):
    user_input = state.get("user_input", "").lower()

    # ✅ Detect email → go to lead
    if re.search(r"\S+@\S+\.\S+", user_input):
        return {
            **state,
            "intent": "high_intent"
        }

    # fallback rules
    if any(word in user_input for word in ["hi", "hello", "hey"]):
        intent = "greeting"
    elif any(word in user_input for word in ["price", "cost", "plan"]):
        intent = "inquiry"
    elif any(word in user_input for word in ["buy", "purchase", "subscribe"]):
        intent = "high_intent"
    else:
        intent = "inquiry"

    return {
        **state,
        "intent": intent
    }