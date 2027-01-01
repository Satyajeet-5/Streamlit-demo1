import streamlit as st

st.set_page_config(
    page_title="My AI Assistant",
    layout="wide"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Header Container
st.markdown("""
<style>
/* Remove top spacing */
.block-container {
    padding-top: 0rem;
}

/* Header */
.st-key-header {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    z-index: 999;
    background: var(--background-color);
    padding: 10px 20px;
    border-bottom: 1px solid var(--secondary-background-color);
}

/* Main content spacing */
.st-key-content {
    padding-top: 65px;
}
</style>
""", unsafe_allow_html=True)

# Header
with st.container(key="header"):

    col1, col2 = st.columns([0.5, 5])

    with col1:
        st.image(
            "https://cdn-icons-png.flaticon.com/512/4712/4712109.png",
            width=40
        )

    with col2:
        st.markdown("### My AI Assistant")


# Conversation Container
conversation = st.container(height=500)

with conversation:

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])


# Input Container
with st.bottom:

    prompt = st.chat_input("Ask anything...")

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        st.rerun()
