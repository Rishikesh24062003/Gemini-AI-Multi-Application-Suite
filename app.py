from dotenv import load_dotenv
import os

import streamlit as st
import google.generativeai as genai


load_dotenv()

MODEL_NAME = "gemini-2.5-flash"
API_KEY = os.getenv("GOOGLE_API_KEY")

model = None
if API_KEY:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel(MODEL_NAME)


def get_gemini_response(prompt: str) -> str:
    """Return a Gemini response for the provided prompt."""
    if not prompt.strip():
        return "Please provide a question before submitting."
    if model is None:
        return "Google API key is missing. Set GOOGLE_API_KEY in your .env file."

    response = model.generate_content(prompt)
    return response.text


st.set_page_config(page_title="Gemini Q&A")
st.title("Gemini Quick Answers")

user_prompt = st.text_input("Ask a question", key="user_prompt")

if st.button("Ask"):
    with st.spinner("Thinking..."):
        reply = get_gemini_response(user_prompt)
    st.subheader("Response")
    st.write(reply)
