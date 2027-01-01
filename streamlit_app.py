
import streamlit as st

st.title("My Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing conversations
for message in st.session_state.messages:

    if message["role"] == "user":
        with st.chat_message("user"):
            st.markdown(message["content"])

    elif message["role"] == "assistant":
        with st.chat_message("assistant"):
            st.markdown(message["content"])

# User input
prompt = st.chat_input("Ask anything...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    response = "Hello! How can I help you?"

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()
