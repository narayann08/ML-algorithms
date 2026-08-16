import streamlit as st
import joblib
import numpy as np

model  = joblib.load("house_price_model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("House Price Prediction")

area     = st.number_input("Living Area (sqft)", value=2000)
bedrooms = st.number_input("Number of Bedrooms", value=3)
year     = st.number_input("Built Year", value=2000)

if st.button("Predict Price"):
    x = np.array([[area, bedrooms, year]])
    x_scaled = scaler.transform(x)
    prediction = model.predict(x_scaled)
    st.success(f"Predicted Price: {prediction[0]:,.2f}")vs