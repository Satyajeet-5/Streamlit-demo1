import streamlit as st

st.set_page_config(
    page_title="My AI Assistant",
    layout="wide"
)

# Header Container
with st.container():

    col1, col2 = st.columns([0.5, 5])

    with col1:
        st.image(
            "https://cdn-icons-png.flaticon.com/512/4712/4712109.png",
            width=40
        )

    with col2:
        st.markdown("### My AI Assistant")


# Conversation Area
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# Input Box (Automatically at bottom)
prompt = st.chat_input("Ask anything...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    st.rerun()
