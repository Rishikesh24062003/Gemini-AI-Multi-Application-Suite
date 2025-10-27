from dotenv import load_dotenv
import os

import streamlit as st
from PIL import Image
import google.generativeai as genai


load_dotenv()

MODEL_NAME = "gemini-2.5-flash"
API_KEY = os.getenv("GOOGLE_API_KEY")

vision_model = None
if API_KEY:
    genai.configure(api_key=API_KEY)
    vision_model = genai.GenerativeModel(MODEL_NAME)


def analyze_image(prompt: str, image: Image.Image | None) -> str:
    if vision_model is None:
        return "Google API key is missing. Set GOOGLE_API_KEY in your .env file."
    if image is None:
        return "Please upload an image to analyze."

    if prompt.strip():
        result = vision_model.generate_content([prompt, image])
    else:
        result = vision_model.generate_content([image])
    return result.text


st.set_page_config(page_title="Gemini Vision Demo")
st.title("Gemini Vision Insights")

prompt = st.text_input("Describe what you'd like to know about the image", key="vision_prompt")
uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

image = None
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)


if st.button("Analyze"):
    with st.spinner("Processing image..."):
        response_text = analyze_image(prompt, image)
    st.subheader("Response")
    st.write(response_text)
