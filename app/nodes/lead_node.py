import re

def lead_node(state):
    user_input = state.get("user_input", "")

    email_match = re.search(r"\S+@\S+\.\S+", user_input)

    if email_match:
        return {
            **state,
            "email": email_match.group(),
            "response": "Thanks! Our team will contact you shortly."
        }

    return {
        **state,
        "response": "Great! Please share your email to get started."
    }