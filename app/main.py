from dotenv import load_dotenv
load_dotenv()

from app.graph import build_graph

graph = build_graph()

print("🤖 AutoStream Agent (Working Version)\n")

state = {
    "user_input": "",
    "intent": None,
    "response": None,
    "name": None,
    "email": None,
    "platform": None,
    "stage": None
}

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    state["user_input"] = user_input

    result = graph.invoke(
        state,
        config={"configurable": {"thread_id": "1"}}
    )

    state.update(result)

    print("Bot:", result.get("response"))