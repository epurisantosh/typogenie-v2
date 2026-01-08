import streamlit as st
from gemini_textgen import generate_telugu_text

def home_page():
    st.set_page_config(page_title="Telugu Text Generator | తెలుగు టెక్స్ట్ జనరేటర్", layout="centered")
    st.markdown("<h2 style='text-align: center;'>Telugu Text Generator | తెలుగు టెక్స్ట్ జనరేటర్</h2>", unsafe_allow_html=True)
    st.markdown("<h4 style='text-align: center; color: #1f77b4;'>🚀 AI-Powered Telugu Text Generation</h4>", unsafe_allow_html=True)

    # Language selection
    language = st.selectbox(
        "Select Input Language | ఇన్పుట్ భాషను ఎంచుకోండి",
        ["English", "Telugu | తెలుగు", "Both | రెండూ"]
    )

    if language == "English":
        prompt_label = "Enter your prompt:"
        button_text = "Generate"
    elif language == "Telugu | తెలుగు":
        prompt_label = "మీ ఆదేశాన్ని నమోదు చేయండి:"
        button_text = "జనరేట్ చేయండి"
    else:  # Both
        prompt_label = "Enter your prompt | మీ ఆదేశాన్ని నమోదు చేయండి:"
        button_text = "Generate | జనరేట్ చేయండి"

    prompt = st.text_area(prompt_label, height=150)

    if st.button(button_text):
        with st.spinner("Generating... | జనరేట్ అవుతోంది..."):
            output = generate_telugu_text(prompt)
            st.markdown("### Result | ఫలితం")
            st.success(output)