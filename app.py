import streamlit as st
import pandas as pd
from preprocessing import clean_text
from sentiment import analyze_sentiment

st.title("Analisis Sentimen Aplikasi SIAP KERJA Kemnaker")
st.write("Aplikasi analisis sentimen ulasan pengguna di Google Play Store")

data = pd.read_csv("dataset/siap_kerja_review.csv")

if st.button("Mulai Analisis"):
    with st.spinner("Menganalisis data..."):
        # preprocessing
        data["clean_review"] = data["review"].astype(str).apply(clean_text)

        # ANALISIS SENTIMEN (BUAT KOLOM DULU)
        data["sentiment"] = data["clean_review"].apply(
            lambda x: analyze_sentiment(x)["label"]
        )

        # MAPPING LABEL (SETELAH KOLOM ADA)
        label_map = {
            "LABEL_0": "Sangat Negatif",
            "LABEL_1": "Negatif",
            "LABEL_2": "Positif",
            "LABEL_3": "Sangat Positif"
        }

        data["sentiment"] = data["sentiment"].map(label_map)

    st.subheader("Distribusi Sentimen")
    st.bar_chart(data["sentiment"].value_counts())

    st.subheader("Contoh Review")
    st.dataframe(data[["review", "sentiment"]].head(10))