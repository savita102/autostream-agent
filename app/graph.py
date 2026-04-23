from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from app.state import AgentState
from app.nodes.intent_node import detect_intent_node
from app.nodes.rag_node import rag_node
from app.nodes.lead_node import lead_node
from app.nodes.tool_node import tool_node
from app.nodes.greeting_node import greeting_node


def route_intent(state):
    intent = state.get("intent", "inquiry") 

    if intent == "greeting":
        return "greeting"

    elif intent == "inquiry":
        return "rag"

    elif intent == "high_intent":
        return "lead"

    return "rag"  


def build_graph():
    builder = StateGraph(AgentState)

    builder.add_node("intent_node", detect_intent_node)
    builder.add_node("greeting", greeting_node)
    builder.add_node("rag", rag_node)
    builder.add_node("lead", lead_node)
    builder.add_node("tool", tool_node)

    builder.set_entry_point("intent_node")

    builder.add_conditional_edges(
        "intent_node",
        route_intent,
        {
            "greeting": "greeting",
            "rag": "rag",
            "lead": "lead"
        }
    )

    builder.add_edge("lead", "tool")
    builder.add_edge("greeting", END)
    builder.add_edge("rag", END)
    builder.add_edge("tool", END)

    return builder.compile(checkpointer=MemorySaver())