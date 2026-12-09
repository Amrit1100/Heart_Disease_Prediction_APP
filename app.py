import streamlit as st
import pandas as pd
import joblib


model = joblib.load("Logistic_Regression.pkl")
scaler = joblib.load("scaler.pkl")
expected_columns = joblib.load("columns.pkl")


st.title("Heart Disease Prediction by Amrit ❤️")
st.markdown("Provide the following details")

age = st.slider("Age", 18, 100, 40)
sex = st.selectbox("Sex", ["M", "F"])
chestPainType = st.selectbox("Chest Pain Type", ["ATA", "NAP","TA"])
restingBP = st.number_input("Resting Blood Pressure (in mm Hg)", 80, 200, 120)
cholesterol = st.number_input("Cholesterol (mg / dl)", 100, 600, 200)
fastingBS = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0 , 1])
restingECG = st.selectbox("Resting Electrocardiographic Results", ["Normal", "ST"])
max_hr = st.slider("Maximum Heart Rate Achieved", 60, 220, 150)
exerciseAngina = st.selectbox("Exercise Induced Angina", ["Y", "N"])
st_slope = st.selectbox("ST Slope", ["Up", "Flat"])


if (st.button("Predict")):
    raw_input = {
        "Age" : age,
        "RestingBp" : restingBP,
        "Sex_" + sex : 1,
        "ChestPainType_" + chestPainType : 1,
        "Cholesterol" : cholesterol,
        "FastingBS" : fastingBS,
        "RestingECG_" + restingECG : 1,
        "MaxHR" : max_hr,
        "ExerciseAngina_" + exerciseAngina : 1,
        "ST_Slope_" + st_slope : 1
    }

    input_df = pd.DataFrame([raw_input])

    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[expected_columns]
    # scaled_input  = scaler.transform(input_df)
    prediction = model.predict(input_df)[0]

    if prediction == 1:
        st.error("The patient is likely to have heart disease.")
    else: 
        st.success("The patient is unlikely to have heart disease.")