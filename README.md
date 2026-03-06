🚗 Insurance Fraud Detection System

A Machine Learning web application that predicts whether an insurance claim is Fraudulent or Genuine using the Random Forest algorithm.

The system analyzes claim details and provides predictions through a Flask web interface.

🔍 Features

✔ Fraud detection using Random Forest
✔ Handles imbalanced data using SMOTE
✔ Interactive Flask web interface
✔ Predicts Fraud / Genuine claim
✔ Saved ML model for future predictions

📊 Dataset

Vehicle Insurance Fraud Dataset containing features like:

Month

WeekOfMonth

DayOfWeek

AccidentArea

Age

Fault

VehicleCategory

VehiclePrice

DriverRating

PastNumberOfClaims

Target Variable:

FraudFound

1 → Fraud

0 → Genuine

🤖 Machine Learning Model

Algorithm used:

Random Forest Classifier

Advantages:

High accuracy

Handles categorical data

Reduces overfitting

Works well with structured datasets

⚙️ Tech Stack

Python

pandas

numpy

scikit-learn

imbalanced-learn

Flask

HTML

Bootstrap

🧠 Project Workflow
Dataset
   ↓
Data Cleaning
   ↓
Feature Encoding
   ↓
Train-Test Split
   ↓
SMOTE (Handle Imbalanced Data)
   ↓
Random Forest Model
   ↓
Model Evaluation
   ↓
Flask Web Application
🚀 Run the Project
Install dependencies
pip install pandas numpy scikit-learn imbalanced-learn flask joblib
Run Flask application
python app.py
Open browser
http://127.0.0.1:5000
📂 Project Structure
insurance-fraud-detection
│
├── app.py
├── model_training.py
├── insurance_fraud_random_forest_model.pkl
├── carclaims.csv
│
├── templates
│   └── index.html
│
└── README.md
