def detect_intent(user_input: str) -> str:
    text = user_input.lower()

    if any(word in text for word in ["hi", "hello", "hey"]):
        return "greeting"

    if any(word in text for word in ["price", "pricing", "cost", "plan"]):
        return "inquiry"

    if any(word in text for word in ["buy", "subscribe", "start", "try", "want"]):
        return "high_intent"

    return "unknown"