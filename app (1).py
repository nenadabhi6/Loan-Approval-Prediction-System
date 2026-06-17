import streamlit as st
import pickle
import numpy as np

# Page Configuration
st.set_page_config(page_title="Loan Approval Prediction System")

# Title
st.title("🏦 Loan Approval Prediction System")

# Load Model
try:
    with open("loan_model.pkl", "rb") as file:
        model = pickle.load(file)
    st.success("Model Loaded Successfully!")
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

# User Inputs
gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["No", "Yes"])
education = st.selectbox("Education", ["Graduate", "Not Graduate"])

income = st.number_input(
    "Applicant Income",
    min_value=0.0,
    value=50000.0,
    step=1000.0
)

loan_amount = st.number_input(
    "Loan Amount",
    min_value=0.0,
    value=150.0,
    step=10.0
)

credit = st.selectbox("Credit History", ["No", "Yes"])

# Encode Inputs
gender = 1 if gender == "Male" else 0
married = 1 if married == "Yes" else 0
education = 1 if education == "Graduate" else 0
credit = 1 if credit == "Yes" else 0

# Predict Button
if st.button("Predict Loan Status"):

    try:
        # Create input array
        data = np.array([
            [
                gender,
                married,
                education,
                income,
                loan_amount,
                credit
            ]
        ])

        # Show input data for debugging
        st.write("Input Data:", data)

        # Predict
        prediction = model.predict(data)

        st.write("Prediction Value:", prediction[0])

        # Result
        if prediction[0] == 1:
            st.success("✅ Loan Approved")
        else:
            st.error("❌ Loan Rejected")

    except Exception as e:
        st.error(f"Prediction Error: {e}")