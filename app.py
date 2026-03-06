from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("insurance_fraud_random_forest_model.pkl")

# Load dataset to get columns
data = pd.read_csv("carclaims.csv")
data = data.drop(["PolicyNumber","RepNumber"], axis=1)
data["FraudFound"] = data["FraudFound"].map({"No":0,"Yes":1})
data = pd.get_dummies(data, drop_first=True)

X = data.drop("FraudFound", axis=1)
model_columns = X.columns


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    Month = request.form["Month"]
    WeekOfMonth = int(request.form["WeekOfMonth"])
    DayOfWeek = request.form["DayOfWeek"]
    AccidentArea = request.form["AccidentArea"]
    Sex = request.form["Sex"]
    Age = int(request.form["Age"])
    Fault = request.form["Fault"]
    VehicleCategory = request.form["VehicleCategory"]
    VehiclePrice = request.form["VehiclePrice"]

    input_data = pd.DataFrame({

        "Month":[Month],
        "WeekOfMonth":[WeekOfMonth],
        "DayOfWeek":[DayOfWeek],
        "AccidentArea":[AccidentArea],
        "Sex":[Sex],
        "Age":[Age],
        "Fault":[Fault],
        "VehicleCategory":[VehicleCategory],
        "VehiclePrice":[VehiclePrice]

    })

    input_data = pd.get_dummies(input_data)

    input_data = input_data.reindex(columns=model_columns, fill_value=0)

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        result = "Fraudulent Claim"
    else:
        result = "Genuine Claim"

    return render_template("index.html", prediction=result)


if __name__ == "__main__":
    app.run(debug=True)