def rag_node(state):
    query = state["user_input"].lower()

    if "price" in query:
        response = "Our Pro plan costs $10/month."
    elif "plan" in query:
        response = "We offer Basic (Free) and Pro ($10/month) plans."
    elif "work" in query:
        response = "AutoStream automates content generation and posting."
    else:
        response = "Can you please clarify your question?"

    return {
        **state,
        "response": response
    }