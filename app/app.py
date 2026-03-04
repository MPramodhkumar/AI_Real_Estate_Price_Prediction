import streamlit as st
import numpy as np
import pickle
import os

# Load model
script_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(script_dir, "../model/house_price_model.pkl")

model = pickle.load(open(model_path, "rb"))

st.title("🏠 Real Estate Price Prediction")

st.write("Enter property and neighborhood details to estimate the house price.")

# User friendly inputs
CRIM = st.number_input("Crime Rate in Area")
ZN = st.number_input("Residential Land Zone Percentage")
INDUS = st.number_input("Industrial Area Percentage")
CHAS = st.number_input("Near River? (1 = Yes, 0 = No)")
NOX = st.number_input("Air Pollution Level (Nitric Oxide Concentration)")
RM = st.number_input("Average Number of Rooms")
AGE = st.number_input("Percentage of Old Houses (Built before 1940)")
DIS = st.number_input("Distance to Employment Centers")
RAD = st.number_input("Accessibility to Highways")
TAX = st.number_input("Property Tax Rate")
PTRATIO = st.number_input("Student–Teacher Ratio in Schools")
B = st.number_input("Neighborhood Demographic Score")
LSTAT = st.number_input("Percentage of Lower Income Population")

input_data = np.array([[CRIM, ZN, INDUS, CHAS, NOX, RM, AGE, DIS, RAD, TAX, PTRATIO, B, LSTAT]])

if st.button("Predict Price"):
    prediction = model.predict(input_data)
    st.success(f"Estimated House Price: ${prediction[0]:,.2f}")