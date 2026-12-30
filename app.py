
# ==========================================
# 1. IMPORT REQUIRED LIBRARIES
# ==========================================

import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv


# ==========================================
# 2. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except (FileNotFoundError, KeyError):
        api_key = None


# ==========================================
# 3. CONFIGURE STREAMLIT PAGE
# ==========================================

st.set_page_config(
    page_title="AI Chatbot",
    page_icon=":material/auto_awesome:",
    layout="centered"
)


if "messages" not in st.session_state:
    st.session_state.messages = []


with st.sidebar:
    st.markdown("### :material/auto_awesome: AI Chatbot")
    st.caption("A thoughtful assistant for whatever is next.")

    if st.button("New chat", icon=":material/edit_square:", width="stretch"):
        st.session_state.messages = []
        st.rerun()

    st.caption("Powered by Groq")


if not api_key:
    st.error(
        "API key not found. Add GROQ_API_KEY to your .env file or to this app's "
        "Secrets in Streamlit Community Cloud."
    )
    st.stop()

client = Groq(api_key=api_key)
MODEL = "openai/gpt-oss-120b"

SUGGESTIONS = [
    (
        ":material/auto_stories:",
        "Make a complex idea simple",
        "Explain quantum computing in simple terms.",
    ),
    (
        ":material/edit_note:",
        "Write something thoughtful",
        "Help me write a thoughtful thank-you note.",
    ),
    (
        ":material/code:",
        "Get unstuck on code",
        "How can I debug a Python function?",
    ),
    (
        ":material/rocket_launch:",
        "Explore a new idea",
        "Give me ideas for a weekend project.",
    ),
]


if not st.session_state.messages:
    st.caption("YOUR PERSONAL AI ASSISTANT")
    st.title("What can I help you with?", text_alignment="center")
    st.caption(
        "A clear answer, a fresh perspective, or a hand with your next idea.",
        text_alignment="center",
    )

    first_column, second_column = st.columns(2)
    for index, (icon, title, prompt) in enumerate(SUGGESTIONS):
        column = first_column if index % 2 == 0 else second_column
        with column.container(border=True):
            if st.button(
                title,
                key=f"suggestion_{index}",
                icon=icon,
                type="tertiary",
                width="stretch",
                wrap=True,
            ):
                user_input = prompt
                break
            st.caption(prompt)
    else:
        user_input = None
else:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = None

chat_prompt = st.chat_input("Message the AI assistant...")
if chat_prompt:
    user_input = chat_prompt


if user_input:
    with st.chat_message("user"):
        st.markdown(user_input)

    system_message = {
        "role": "system",
        "content": (
            "You are a helpful, friendly and intelligent AI assistant. "
            "Answer questions clearly and accurately. "
            "Explain difficult concepts in simple language. "
            "If you do not know something, say so honestly."
        )
    }

    conversation = [
        system_message,
        *st.session_state.messages,
        {"role": "user", "content": user_input}
    ]

    try:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = client.chat.completions.create(
                    model=MODEL,
                    messages=conversation,
                    temperature=0.7,
                    max_completion_tokens=1024
                )

                ai_response = response.choices[0].message.content

            st.markdown(ai_response)

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        st.session_state.messages.append({
            "role": "assistant",
            "content": ai_response
        })

    except Exception as error:
        st.error(f"Something went wrong: {error}")
