import streamlit as st
import pandas as pd
import numpy as np
import pickle

def load_model():
    with open('health_model.pkl', 'rb') as file:
        model = pickle.load(file)
    return model

model = load_model()

# ============================
# Streamlit App UI
# ============================
st.title("🚩 Credit Card Fraud Detection App")

st.markdown("""
This app predicts whether a transaction is **Fraudulent (1)** or **Not Fraudulent (0)**  
using your trained **Decision Tree Classifier** ✅
""")

# ============================
# Collect User Inputs
# ============================
st.header("📌 Enter Transaction Details")

# Numeric Features
amt = st.number_input('Transaction Amount ($)', min_value=0.0, step=0.1)
city_pop = st.number_input('City Population', min_value=0, step=100)
year = st.selectbox('Transaction Year', [2019, 2020])
month = st.slider('Transaction Month', 1, 12)
day = st.slider('Transaction Day', 1, 31)
hour = st.slider('Transaction Hour', 0, 23)

# Example One-Hot Encoded Categories
st.markdown("### Transaction Category (Check all applicable)")
category_food_dining = st.checkbox('Food Dining')
category_gas_transport = st.checkbox('Gas Transport')
category_grocery_pos = st.checkbox('Grocery POS')
category_travel = st.checkbox('Travel')
category_health_fitness = st.checkbox('Health Fitness')

st.markdown("### Gender")
gender_M = st.c_
