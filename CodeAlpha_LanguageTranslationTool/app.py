import streamlit as st
from deep_translator import GoogleTranslator
import pyperclip

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 AI Language Translation Tool")
st.write("Translate text into multiple languages.")

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

source = st.selectbox("Source Language", list(languages.keys()))
target = st.selectbox("Target Language", list(languages.keys()), index=1)

text = st.text_area("Enter Text", height=150)

if st.button("Translate"):

    if text.strip() == "":
        st.warning("Please enter some text.")

    else:
        try:
            translated = GoogleTranslator(
                source=languages[source],
                target=languages[target]
            ).translate(text)

            st.success("Translation Completed!")

            st.text_area(
                "Translated Text",
                translated,
                height=150
            )

            if st.button("Copy Translation"):
                pyperclip.copy(translated)
                st.success("Copied to clipboard!")

        except Exception as e:
            st.error(f"Error: {e}")