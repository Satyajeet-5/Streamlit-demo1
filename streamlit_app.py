
import streamlit as st

st.set_page_config(layout="wide")

# Sidebar
with st.sidebar:

    st.title("My Chatbot")

    if st.button("＋ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.subheader("Recent Chats")

    st.button("Chat 1", use_container_width=True)
    st.button("Chat 2", use_container_width=True)
    st.button("Chat 3", use_container_width=True)

    st.divider()

    st.button("⚙️ Settings", use_container_width=True)


# Main Chat Area
st.title("Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display conversations
for message in st.session_state.messages:

    with st.chat_message(message["role"], width="stretch"):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Ask anything...", width="stretch")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    response = "This is the AI response."

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()
