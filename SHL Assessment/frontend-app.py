import streamlit as st
import requests

st.title("SHL Assessment Recommender")

query = st.text_area("Enter Job Description")

if st.button("Recommend"):
    r = requests.post(
        "http://localhost:8000/recommend",
        json={"query": query}
    ).json()

    for a in r["recommended_assessments"]:
        st.markdown(f"**{a['name']}**  \n{a['url']}")
