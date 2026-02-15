import os
import streamlit as st
import pandas as pd
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "model.pkl")
model = joblib.load(model_path)

st.title("Crab Age Prediction 🦀")
st.write("Enter crab measurements to estimate age.")

sex = st.selectbox("Sex", ["M", "F", "I"])
length = st.number_input("Length", 0.0, 1.0, 0.5)
diameter = st.number_input("Diameter", 0.0, 1.0, 0.4)
height = st.number_input("Height", 0.0, 1.0, 0.15)
weight = st.number_input("Whole Weight", 0.0, 5.0, 1.0)
shucked = st.number_input("Shucked Weight", 0.0, 3.0, 0.5)
viscera = st.number_input("Viscera Weight", 0.0, 2.0, 0.2)
shell = st.number_input("Shell Weight", 0.0, 2.0, 0.3)

input_data = pd.DataFrame({
    "Sex": [sex],
    "Length": [length],
    "Diameter": [diameter],
    "Height": [height],
    "Whole weight": [weight],
    "Shucked weight": [shucked],
    "Viscera weight": [viscera],
    "Shell weight": [shell]
})

input_data["Sex"] = input_data["Sex"].astype("category").cat.codes

if st.button("Predict Age"):
    prediction = model.predict(input_data)[0]
    st.success(f"Estimated Age: {prediction:.2f}")
