# Premium Prediction for Health / Life Insurance

An end-to-end machine learning project that loads an Excel dataset (`premiums.xlsx`), cleans data inconsistencies, scales selected features, and serves annual insurance premium predictions through a Streamlit web app.

## Project Structure

```text
ML_project/
├── artifacts/
│   ├── model.joblib
│   └── scaler.joblib
├── premiums.xlsx
├── app.py              # Streamlit frontend
└── notebook.ipynb      # EDA, cleaning, training, and artifact export
