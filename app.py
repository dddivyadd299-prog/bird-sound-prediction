import io
import joblib
import numpy as np
import librosa
import requests
import streamlit as st

st.title("Bird Sound Identifier")
st.write("Upload a bird sound recording to identify the bird.")

audio_file = st.file_uploader("Bird sound file", type=["wav", "mp3", "ogg", "oga"])


def extract_features(data):
    y, sr = librosa.load(io.BytesIO(data), sr=22050, duration=10)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=40)
    return np.concatenate([mfcc.mean(axis=1), mfcc.std(axis=1)])


if audio_file:
    st.audio(audio_file)

if st.button("Identify bird") and audio_file:
    try:
        model = joblib.load("bird_model.joblib")
        features = extract_features(audio_file.getvalue())
        probs = model.predict_proba([features])[0]
        best = probs.argmax()
        name = model.classes_[best].replace("_", " ")

        st.subheader(name)
        st.write(f"Confidence: {probs[best] * 100:.1f}%")

        wiki = requests.get(
            "https://en.wikipedia.org/api/rest_v1/page/summary/" + name.replace(" ", "_"),
            headers={"User-Agent": "bird-sound-identifier/1.0"}, timeout=10).json()
        if wiki.get("thumbnail"):
            st.image(wiki["thumbnail"]["source"], caption=name)
        if wiki.get("extract"):
            st.write(wiki["extract"])
    except Exception as e:
        st.error(f"Error: {e}")