from app.tools import mock_lead_capture

def tool_node(state):
    if state.get("name") and state.get("email") and state.get("platform"):
        mock_lead_capture(
            state["name"],
            state["email"],
            state["platform"]
        )

        return {
            **state,
            "response": "🎉 Lead captured successfully!"
        }

    return state