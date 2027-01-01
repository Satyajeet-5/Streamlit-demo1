
import streamlit as st

st.set_page_config(
    page_title="AI Chatbot",
    layout="wide"
)

# Initialize conversation history

if "messages" not in st.session_state:
    st.session_state.messages = []


# -------------------------
# HEADER
# -------------------------

with st.container():

    col1, col2, col3 = st.columns([2, 2, 1])

    with col1:
        st.subheader("ChatGPT")

    with col2:
        model = st.selectbox(
            "Model",
            ["GPT Model", "Llama", "Gemma"],
            label_visibility="collapsed"
        )

    with col3:
        with st.popover("More"):
            st.write("Settings")

st.divider()


# -------------------------
# BODY
# -------------------------

with st.container():

    # Conversation History

    with st.container(height=450):

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):
                st.write(message["content"])


    # Input Section

    prompt = st.chat_input("Ask anything...")

    if prompt:

        # Store user message

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        # Generate sample AI response

        response = f"You said: {prompt}"

        # Store AI response

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        # Refresh application

        st.rerun()


# -------------------------
# FOOTER
# -------------------------

st.divider()

st.caption("AI can make mistakes. Check important information.")
