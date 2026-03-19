import streamlit as st
import requests

st.set_page_config(page_title="IT Ticket Copilot", layout="centered")

st.title("💡 Intelligent IT Ticket Copilot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# User input
user_input = st.chat_input("Describe your issue...")

if user_input:
    # Show user message
    st.chat_message("user").write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    try:
        response = requests.get(
            "http://127.0.0.1:8000/ask",
            params={"query": user_input}
        )
        data = response.json()
        ai_reply = data["ai_response"]

    except:
        ai_reply = "❌ Backend not running"

    # Show AI response
    st.chat_message("assistant").write(ai_reply)
    st.session_state.messages.append({"role": "assistant", "content": ai_reply})
