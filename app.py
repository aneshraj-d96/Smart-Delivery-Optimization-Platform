# app.py
import streamlit as st
import joblib
import pandas as pd

model = joblib.load('C:\\Users\\Dhusyath\\Downloads\\PROJECTS_DA\\PROJECTS_DA\\smart delivery opt\\delivery_delay_model.pkl')

st.title("Smart Delivery Optimization Platform")
st.subheader("Predict Delivery Delay Risk")

# Inputs
distance = st.slider("Distance (km)", 1.0, 50.0, 10.0)
estimated_time = st.slider("Estimated Time (min)", 20, 240, 60)
actual_time = st.slider("Actual Time (min)", 15, 300, 70)
region = st.selectbox("Region", ["Urban", "Suburban", "Rural"])
mode = st.selectbox("Delivery Mode", ["Bike", "Van", "Truck", "Drone"])
weather = st.selectbox("Weather", ["Clear", "Rain", "Storm", "Fog"])

# Prepare input
input_dict = {
    "distance_km": distance,
    "estimated_time_min": estimated_time,
    "actual_time_min": actual_time,
    f"region_{region}": 1,
    f"delivery_mode_{mode}": 1,
    f"weather_{weather}": 1
}

# Fill missing columns
model_features = model.feature_names_in_
input_df = pd.DataFrame([{col: input_dict.get(col, 0) for col in model_features}])

if st.button("Predict Delay Risk"):
    prediction = model.predict(input_df)[0]
    st.write(f"Raw Prediction Value: {prediction}")
    result = "Delayed" if prediction == 1 else "On Time"
    st.success(f"📦 Predicted Delivery Status: {result}")
