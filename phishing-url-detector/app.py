"""Run with: streamlit run app.py"""
import streamlit as st
from ml_detector import load_model, predict_url

st.set_page_config(page_title="Phishing URL Detector", page_icon="🛡️",
                   layout="centered")
st.title("🛡️ Phishing URL Detection")
st.write("Check a URL with a small machine-learning demonstration model.")
st.warning(
    "Educational demo only. The included dataset is small and illustrative. "
    "A low-risk result does not mean a website is safe. Do not enter passwords "
    "or sensitive information based only on this tool."
)

@st.cache_resource
def get_model():
    return load_model()

url = st.text_input("Enter a URL", placeholder="https://example.com")
if st.button("Analyze URL", type="primary"):
    if not url.strip():
        st.error("Please enter a URL first.")
    else:
        try:
            result = predict_url(url, get_model())
            st.subheader(result["verdict"])
            st.metric("Model phishing-like score", f"{result['score']:.1%}")
            if result["label"] == 1:
                st.error("The model found patterns similar to its phishing-like training examples.")
            else:
                st.success("The model found patterns more similar to its lower-risk examples.")
            st.caption("This is a model score, not a verified probability of malicious activity.")
            st.code(result["url"])
        except Exception as exc:
            st.error(f"Could not analyze this input: {exc}")

with st.expander("How does it work?"):
    st.markdown(
        "The app converts URL character sequences into TF-IDF features and "
        "uses logistic regression to classify patterns. It does not visit the "
        "website, inspect its page, or query a live threat-intelligence service."
    )
