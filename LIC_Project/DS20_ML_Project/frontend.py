# frontend
# Libraries
import joblib  # To use the model and scaler's
import pandas as pd    # receive user input in dataframe format
import streamlit as st  # to build frontend
from pathlib import Path   # help to access the files in the folder

# BASE = ML_project
BASE = Path(__file__).parent  # to get the path of parent folder

# download the model using joblib
model = joblib.load(BASE/"artifacts"/"model.joblib")

# download the scaler_data = scaler & cols_to_scale 
scaler_data = joblib.load(BASE/"artifacts"/"scaler.joblib")

scaler = scaler_data["scaler"]
scale_cols = scaler_data["cols_to_scale"]

"""
cols_to_scale = ['Age', 'Region', 'Number Of Dependants', 'BMI_Category',
       'Income_Lakhs', 'Medical History', 'Insurance_Plan','Gender_Male', 
       'Smoking_Status_Occasional', 'Smoking_Status_Regular',
       'Employment_Status_Salaried', 'Employment_Status_Self-Employed']
       
       
Gender : 
['Male', 'Female']
Region : 
['Northwest', 'Southeast', 'Northeast', 'Southwest']
Marital_status : 
['Unmarried', 'Married']
BMI_Category : 
['Normal', 'Obesity', 'Overweight', 'Underweight']
Smoking_Status :
[    'No Smoking',        'Regular',     'Occasional',      'Smoking=0',
 'Does Not Smoke',    'Not Smoking']
Employment_Status : 
['Salaried', 'Self-Employed', 'Freelancer']
Income_Level : 
['<10L', '10L - 25L', '> 40L', '25L - 40L']
Medical History : 
[                           'Diabetes',                 'High blood pressure',
                          'No Disease',      'Diabetes & High blood pressure',
                             'Thyroid',                       'Heart disease',
 'High blood pressure & Heart disease',                  'Diabetes & Thyroid',
            'Diabetes & Heart disease']
Insurance_Plan : 
['Bronze', 'Silver', 'Gold']

"""

categories = {
    "Insurance_Plan": {'Bronze': 0, 'Silver': 1, 'Gold': 2},
    'Region': {'Northwest': 1, 'Southeast': 2, 'Northeast': 0, 'Southwest': 4},
    # Verify these 4 numbers match your training notebook's encoding!
    'BMI_Category': {'Underweight': 0, 'Normal': 1, 'Overweight': 2, 'Obesity': 3},
    "Medical History": {
        'Diabetes': 6,
        'High blood pressure': 6,
        'Thyroid': 5,
        'Heart disease': 8,
        'No Disease': 0,
        'Diabetes & High blood pressure': 12,
        'High blood pressure & Heart disease': 14,
        'Diabetes & Thyroid': 11,
        'Diabetes & Heart disease': 14
    },
    "Gender": {'Female': 0, 'Male': 1},
    "Smoking_Status": {'No Smoking': (0, 0), 'Regular': (0, 1), 'Occasional': (1, 0)},
    "Employment_Status": {'Salaried': (1, 0), 'Self-Employed': (0, 1), 'Freelancer': (0, 0)}
}


# Input -> convert category to numeric -> scale the values -> predict the output

"""
cols_to_scale = ['Age', 'Region', 'Number Of Dependants', 'BMI_Category',
       'Income_Lakhs', 'Medical History', 'Insurance_Plan','Gender_Male', 
       'Smoking_Status_Occasional', 'Smoking_Status_Regular',
       'Employment_Status_Salaried', 'Employment_Status_Self-Employed']
       
"""

st.title("Premium prediction for Life Insurance")
# receive the user data
with st.form("input"):
    age = st.number_input("Age", min_value = 18, max_value = 100, value = 20)
    region = st.selectbox("Region", categories["Region"])
    dependents = st.number_input("Number of Dependants", min_value = 0, max_value = 5, value = 0)
    bmi = st.selectbox("BMI Category", categories["BMI_Category"])
    income = st.number_input("Income", min_value = 0, max_value = 100, value = 10)
    history = st.selectbox("Medical History", categories["Medical History"])
    plan = st.selectbox("Insurance Plan", categories["Insurance_Plan"])
    gender = st.selectbox("Gender", categories["Gender"])
    smoking = st.selectbox("Smoking Status", categories["Smoking_Status"])
    employment = st.selectbox("Employment Status", categories["Employment_Status"])
    submitted = st.form_submit_button("Submit the details")

# convert the user input into datframe format such a way that your ML Understand it

if submitted:
    data_df = pd.DataFrame([{
        "Age": age,
        "Region": categories["Region"][region],
        "Number Of Dependants": dependents,
        "BMI_Category": categories["BMI_Category"][bmi],
        "Income_Lakhs": income,
        "Medical History": categories['Medical History'][history],
        "Insurance_Plan": categories["Insurance_Plan"][plan],
        "Gender_Male": categories["Gender"][gender],
        "Smoking_Status_Occasional": categories["Smoking_Status"][smoking][0],
        "Smoking_Status_Regular": categories["Smoking_Status"][smoking][1],
        "Employment_Status_Salaried": categories["Employment_Status"][employment][0],
        "Employment_Status_Self-Employed": categories["Employment_Status"][employment][1]
    }])

    # Ensure column order matches what the model expects
    data_df[scale_cols] = scaler.transform(data_df[scale_cols])
    predicted_premium = model.predict(data_df)
    st.success(f"Premium need to pay: {predicted_premium[0]:,.2f}")
