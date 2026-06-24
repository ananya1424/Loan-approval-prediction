from flask import Flask, render_template, request
import joblib
import pandas as pd
import os
import traceback
import sys

app = Flask(__name__, template_folder="templates")

model = None

def get_model():
    global model
    if model is None:
        try:
            print("Python running from:", sys.executable)

            model_path = os.path.join("model", "loan_model.pkl")
            model = joblib.load(model_path)

            print("Model loaded successfully")

        except Exception as e:
            print("ERROR WHILE LOADING MODEL:")
            traceback.print_exc()
            return None
    return model


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        income = float(request.form["income"])
        loan_amount = float(request.form["loan"])
        credit_score = float(request.form["credit"])

        df = pd.DataFrame(
            [[income, loan_amount, credit_score]],
            columns=["Income", "LoanAmount", "CreditScore"]
        )

        print("Input Data:\n", df)

        mdl = get_model()
        if mdl is None:
            return "Model failed to load. Check terminal."

        pred = int(mdl.predict(df)[0])

        result = "Loan Approved" if pred == 1 else "Loan Rejected"

        return render_template("result.html", result=result)

    except Exception as e:
        print("ERROR DURING PREDICTION:")
        traceback.print_exc()
        return f"Error occurred: {e}"


if __name__ == "__main__":
    app.run(debug=True)