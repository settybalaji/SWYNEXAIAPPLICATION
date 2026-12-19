"""Streamlit demo: paste a message, see whether it looks like spam."""
import os

import joblib
import streamlit as st

st.set_page_config(page_title="Spam Message Detector", page_icon="🛡️")
st.title("🛡️ Spam Message Detector")
st.write("A beginner-friendly AI app. Paste a message and the model estimates if it is spam.")


@st.cache_resource
def load_model():
    path = "model/spam_model.joblib"
    if not os.path.exists(path):
        st.error("Model not found. Run `python train.py` first.")
        st.stop()
    return joblib.load(path)


model = load_model()

examples = {
    "(choose an example)": "",
    "Prize scam": "Congratulations! You won a free gift card. Click the link to claim now",
    "Normal message": "Can you send me the notes from today's class?",
}
choice = st.selectbox("Try an example", list(examples))
text = st.text_area("Message", value=examples[choice], height=120)

if st.button("Check message") and text.strip():
    proba = model.predict_proba([text])[0]
    classes = list(model.classes_)
    spam_p = proba[classes.index("spam")]
    if spam_p >= 0.5:
        st.error(f"Likely SPAM ({spam_p:.0%} confidence)")
    else:
        st.success(f"Likely NOT spam ({1 - spam_p:.0%} confidence)")
    st.progress(float(spam_p), text="Spam probability")
    st.caption("This is a small demo model. It can be wrong, so do not rely on it alone.")
