
import streamlit as st
import uuid

st.set_page_config(
    page_title="My AI",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>

.stApp {
    background-color: #212121;
    color: white;
}

section[data-testid="stSidebar"] {
    background-color: #171717;
}

.block-container {
    max-width: 850px;
    padding-top: 3rem;
    padding-bottom: 7rem;
}

.stButton button {
    border-radius: 8px;
    text-align: left;
}

[data-testid="stChatInput"] {
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)


# Initialize session state

if "chats" not in st.session_state:
    st.session_state.chats = {}

if "active_chat" not in st.session_state:
    st.session_state.active_chat = None


# Create new chat

def create_chat():

    chat_id = str(uuid.uuid4())

    st.session_state.chats[chat_id] = {
        "title": "New Chat",
        "messages": []
    }

    st.session_state.active_chat = chat_id


# Initialize first chat

if not st.session_state.chats:
    create_chat()


# Sidebar

with st.sidebar:

    st.title("🤖 My AI")

    if st.button(
        "＋ New Chat",
        use_container_width=True
    ):
        create_chat()
        st.rerun()

    st.divider()

    st.subheader("Your Conversations")

    for chat_id, chat in reversed(
        list(st.session_state.chats.items())
    ):

        if st.button(
            chat["title"],
            key=chat_id,
            icon=":material/chat:",
            use_container_width=True
        ):

            st.session_state.active_chat = chat_id
            st.rerun()


# Active conversation

chat = st.session_state.chats[
    st.session_state.active_chat
]


# Main chat area

if not chat["messages"]:

    st.title("How can I help you today?")

else:

    st.title(chat["title"])


# Display messages

for message in chat["messages"]:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input

prompt = st.chat_input("Message My AI...")

if prompt:

    chat["messages"].append({
        "role": "user",
        "content": prompt
    })

    if chat["title"] == "New Chat":
        chat["title"] = prompt[:35]

    st.rerun()
