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


def stream_response(prompt: str):
    """Yield streaming chunks for the user's prompt."""
    if not prompt.strip():
        yield "Please enter a message to continue."
        return
    if chat_session is None:
        yield "Google API key is missing. Set GOOGLE_API_KEY in your .env file."
        return

    for chunk in chat_session.send_message(prompt, stream=True):
        if chunk.text:
            yield chunk.text


st.set_page_config(page_title="Gemini Streaming Chat")
st.title("Gemini Streaming Chat")

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

for role, content in st.session_state["chat_history"]:
    with st.chat_message(role):
        st.markdown(content)

user_prompt = st.chat_input("Ask something about the world, coding, or more...")

if user_prompt is not None:
    st.session_state["chat_history"].append(("user", user_prompt))
    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        accumulated = ""
        for chunk_text in stream_response(user_prompt):
            accumulated += chunk_text
            placeholder.markdown(accumulated)

    st.session_state["chat_history"].append(("assistant", accumulated))
