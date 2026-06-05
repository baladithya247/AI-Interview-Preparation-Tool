import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("AI Interview Preparation Tool")

role = st.text_input("Enter Job Role")

if st.button("Generate Interview Questions"):

    response = requests.post(
        f"{API_URL}/generate",
        json={"role": role}
    )

    if response.status_code == 200:
        result = response.json()
        st.write(result["response"])

st.subheader("Mock Interview")

user_answer = st.text_input("Enter your answer")

if st.button("Submit Answer"):

    response = requests.post(
        f"{API_URL}/mock_interview",
        json={
            "role": role,
            "message": user_answer
        }
    )

    if response.status_code == 200:
        result = response.json()
        st.write(result["response"])