import streamlit as st

st.set_page_config(
    page_title="My AI Assistant",
    layout="wide"
)

logo_url = "https://cdn-icons-png.flaticon.com/512/4712/4712109.png"

# Header Container
with st.container():

    col1, col2 = st.columns([0.5, 5])

    with col1:
        st.image(logo_url, width=40)

    with col2:
        st.markdown("### My AI Assistant")


# Main Content Container
with st.container():

    # Conversation Area
    with st.container():

        st.chat_message("user").write(
            "Explain artificial intelligence."
        )

        st.chat_message("assistant").write(
            "Artificial intelligence is a branch of computer science."
        )

    # Input Area
    prompt = st.chat_input("Ask anything...")

    if prompt:
        st.chat_message("user").write(prompt)
