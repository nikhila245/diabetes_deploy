#!/usr/bin/env python
# coding: utf-8

# In[5]:


import streamlit as st
import joblib
import numpy as np
# Load model and scaler
model = joblib.load("model.pkl")
st.set_page_config(page_title="Diabetes prediction", page_icon="🩺")
st.title("🩺 Diabetes Prediction")
st.write("Enter the feature values below to predict the diabetes.")
# User Inputs
OGTT = st.number_input("OGTT", min_value=0.0, format="%.4f")
BMI = st.number_input("BMI", min_value=0.0, format="%.4f")
Age = st.number_input("Age", min_value=0.0, format="%.4f")
DBP = st.number_input("DBP", min_value=0.0, format="%.4f")
Gender = st.number_input("Gender", min_value=0.0, format="%.4f")
if st.button("Predict Diabetes"):
    input_data = np.array([[
        OGTT,
        BMI,
        Age,
        DBP,
        Gender
    ]])
    # Predict
    prediction = model.predict(input_data)
    # Display Result
    if prediction[0] == "yes" or prediction[0] == 1:
        st.error("🔴 Diabetes: yes")
    else:
        st.success("🟢 Diabetes: No")


# In[ ]:




