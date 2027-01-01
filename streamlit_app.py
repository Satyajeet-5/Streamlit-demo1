
import streamlit as st

st.set_page_config(
    page_title="AI Chatbot",
    layout="wide"
)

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
            st.write("Help")

st.divider()


# -------------------------
# BODY
# -------------------------

with st.container():

    # Conversation History

    with st.container(height=450):

        with st.chat_message("user"):
            st.write("Hello!")

        with st.chat_message("assistant"):
            st.write("Hello! How can I help you?")

        with st.chat_message("user"):
            st.write("Explain Streamlit.")

        with st.chat_message("assistant"):
            st.write(
                "Streamlit is a Python framework "
                "used to create interactive web applications."
            )

    # Input Section

    prompt = st.chat_input("Ask anything...")

    if prompt:

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            st.write("This is a sample AI response.")


# -------------------------
# FOOTER
# -------------------------

st.divider()

st.caption(
    "AI can make mistakes. Check important information."
)
