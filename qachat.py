genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

from dotenv import load_dotenv
import os

import streamlit as st
import google.generativeai as genai


load_dotenv()

MODEL_NAME = "gemini-2.5-flash"
API_KEY = os.getenv("GOOGLE_API_KEY")

chat_session = None
if API_KEY:
    genai.configure(api_key=API_KEY)
    chat_session = genai.GenerativeModel(MODEL_NAME).start_chat(history=[])


def get_completion(prompt: str) -> str:
    """Return a full response and update the shared chat session."""
    if not prompt.strip():
        return "Please provide a prompt to continue."
    if chat_session is None:
        return "Google API key is missing. Set GOOGLE_API_KEY in your .env file."

    result = chat_session.send_message(prompt)
    return result.text


st.set_page_config(page_title="Gemini Session Chat")
st.title("Gemini Session Chat")

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

prompt = st.text_input("Start the conversation", key="session_prompt")

if st.button("Send"):
    reply = get_completion(prompt)
    if prompt.strip():
        st.session_state["chat_history"].append(("user", prompt))
    if reply:
        st.session_state["chat_history"].append(("assistant", reply))

if st.session_state["chat_history"]:
    st.subheader("Conversation")
    for role, message in st.session_state["chat_history"]:
        label = "You" if role == "user" else "Assistant"
        st.markdown(f"**{label}:** {message}")






