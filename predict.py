import joblib
import pandas as pd

model = joblib.load("model/loan_model.pkl")

income = 45000
loan_amount = 20000
credit_score = 680

# Build a DataFrame with the same column names used during training
test_df = pd.DataFrame([[income, loan_amount, credit_score]],
                       columns=["Income", "LoanAmount", "CreditScore"])

prediction = model.predict(test_df)

if prediction[0] == 1:
    print("Loan Approved ✔")
else:
    print("Loan Rejected ❌")