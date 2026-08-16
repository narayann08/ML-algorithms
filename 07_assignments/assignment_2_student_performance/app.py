import streamlit as st
import joblib
import numpy as np

model  = joblib.load("student_model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("Student Pass/Fail Prediction")

gender  = st.selectbox("Gender", ["Female", "Male"])
math    = st.number_input("Math Score", min_value=0, max_value=100, value=70)
reading = st.number_input("Reading Score", min_value=0, max_value=100, value=70)
writing = st.number_input("Writing Score", min_value=0, max_value=100, value=70)

if st.button("Predict"):
    gender_enc = 1 if gender == "Male" else 0
    total      = math + reading + writing
    x          = np.array([[gender_enc, math, reading, writing, total]])
    x_scaled   = scaler.transform(x)
    prediction = model.predict(x_scaled)

    if prediction[0] == 1:
        st.success("Result: Pass")
    else:
        st.error("Result: Fail")