import streamlit as st
from app.graph import build_graph

graph = build_graph()

st.set_page_config(page_title="AutoStream Agent", layout="centered")
st.title("🤖 AutoStream AI Agent")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = "session_1"

# Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Input
user_input = st.chat_input("Ask something...")

if user_input:
    st.chat_message("user").write(user_input)

    state = {
        "user_input": user_input,
        "intent": None,
        "response": None
    }

    result = graph.invoke(
        state,
        config={
            "configurable": {
                "thread_id": st.session_state.thread_id
            }
        }
    )

    bot_response = result.get("response", "⚠️ No response generated")

    st.chat_message("assistant").write(bot_response)

    st.session_state.messages.append({"role": "user", "content": user_input})
    st.session_state.messages.append({"role": "assistant", "content": bot_response})