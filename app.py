import streamlit as st
from services.gemini_service import generate_response

# ------------------ PAGE CONFIG ------------------ #
st.set_page_config(
    page_title="AI Career Advisor",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI Career Advisor Chatbot")
st.markdown("Helping students in India with structured career guidance.")

# ------------------ SESSION MEMORY ------------------ #
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------ SIDEBAR ------------------ #
with st.sidebar:
    st.header("🚀 Popular Careers")

    if st.button("Data Scientist"):
        st.session_state.messages.append({
            "role": "user",
            "content": "How to become a Data Scientist in India?"
        })

    if st.button("AI Engineer"):
        st.session_state.messages.append({
            "role": "user",
            "content": "How to become an AI Engineer in India?"
        })

    if st.button("Cybersecurity"):
        st.session_state.messages.append({
            "role": "user",
            "content": "How to start a career in Cybersecurity in India?"
        })

    st.divider()

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ------------------ DISPLAY CHAT ------------------ #
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ------------------ USER INPUT ------------------ #
user_input = st.chat_input("Ask your career question...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

# ------------------ GENERATE RESPONSE ------------------ #
if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
    last_question = st.session_state.messages[-1]["content"]

    with st.chat_message("assistant"):
        with st.spinner("Analyzing career path..."):
            ai_reply = generate_response(last_question)
            st.markdown(ai_reply)

    st.session_state.messages.append(
        {"role": "assistant", "content": ai_reply}
    )
