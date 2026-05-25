import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("model.pkl")

st.title("Titanic Survival Prediction")

# Inputs
pclass = st.selectbox("Passenger Class", [1, 2, 3])

sex = st.selectbox("Gender", ["Male", "Female"])

age = st.number_input("Age", min_value=1, max_value=100)

fare = st.number_input("Fare", min_value=0.0)

# Convert gender
sex_value = 1 if sex == "Male" else 0

# Prediction button
if st.button("Predict"):

    features = np.array([[pclass, sex_value, age, fare]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        st.success("Passenger Survived")
    else:
        st.error("Passenger Did Not Survive")
