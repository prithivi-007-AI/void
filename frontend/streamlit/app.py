import streamlit as st
from PIL import Image
import base64
import os

# --- Page Configuration ---
st.set_page_config(
    page_title="MARK AI",
    page_icon="🤖",
    layout="wide",
)

# --- Asset Loading ---
def load_image(image_path):
    """Loads an image and returns it."""
    if os.path.exists(image_path):
        return Image.open(image_path)
    return None

def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def get_img_with_href(local_img_path):
    if os.path.exists(local_img_path):
        img_format = local_img_path.split('.')[-1]
        bin_str = get_base64_of_bin_file(local_img_path)
        html_code = f'''

        '''
        return html_code
    return ""

# --- Local CSS ---
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# --- Backend Function Placeholders ---
# Replace these with your actual backend functions.
def summarize_text(text):
    # Placeholder: Replace with your text summarization logic
    return f"This is a summary of the text: '{text[:50]}...'"

def classify_image(image):
    # Placeholder: Replace with your image classification logic
    return "This image is classified as: 'Retro'."

def analyze_sentiment(text):
    # Placeholder: Replace with your sentiment analysis logic
    return f"The sentiment of '{text}' is: 'Positive'."


# --- Main Application ---
def main():
    # Load CSS
    local_css("style.css")

    # --- Sidebar ---
    with st.sidebar:
        image_path = './static/Gemini_Generated_Image_3oeddw3oeddw3oed__1_-removebg-preview.png'
        if os.path.exists(image_path):
            st.markdown(get_img_with_href(image_path), unsafe_allow_html=True)
        else:
            st.warning("Image not found. Please add it to the `static` directory.")
        st.header("MARK AI")

        theme = st.selectbox("Choose a Theme", ["Light", "Dark"])

        if theme == "Dark":
            st.markdown('<div class="dark-mode">', unsafe_allow_html=True)
        else:
            st.markdown('<div class="light-mode">', unsafe_allow_html=True)

        page = st.radio("Navigation", ["Home", "Text Summarization", "Image Classification", "Sentiment Analysis"])
        st.markdown("---")
        st.info("A retro-themed AI application.")


    # --- Page Content ---
    if page == "Home":
        st.title("Welcome to MARK AI")
        st.markdown("### Your retro-themed AI assistant.")
        st.write("Navigate through the different AI functionalities using the sidebar.")
        image = load_image(image_path)
        if image:
            st.image(image, width=400)


    elif page == "Text Summarization":
        st.title("Text Summarization")
        st.markdown("#### Enter the text you want to summarize below.")

        text_to_.summarize = st.text_area("Input Text", height=200)

        if st.button("Summarize"):
            if text_to_summarize:
                with st.spinner("Summarizing..."):
                    summary = summarize_text(text_to_summarize)
                    st.success("Summary:")
                    st.write(summary)
            else:
                st.warning("Please enter some text to summarize.")


    elif page == "Image Classification":
        st.title("Image Classification")
        st.markdown("#### Upload an image to classify.")

        uploaded_image = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

        if uploaded_image is not None:
            image = Image.open(uploaded_image)
            st.image(image, caption='Uploaded Image.', use_column_width=True)

            if st.button("Classify Image"):
                with st.spinner("Classifying..."):
                    classification = classify_image(image)
                    st.success("Classification Result:")
                    st.write(classification)
        else:
            st.info("Please upload an image to classify.")


    elif page == "Sentiment Analysis":
        st.title("Sentiment Analysis")
        st.markdown("#### Enter a sentence to analyze its sentiment.")

        text_to_analyze = st.text_input("Input Sentence")

        if st.button("Analyze Sentiment"):
            if text_to_analyze:
                with st.spinner("Analyzing..."):
                    sentiment = analyze_sentiment(text_to_analyze)
                    st.success("Sentiment:")
                    st.write(sentiment)
            else:
                st.warning("Please enter a sentence.")

    if theme == "Dark":
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()
