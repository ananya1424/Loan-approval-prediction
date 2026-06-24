print("Train file started running...")

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import joblib
import os

os.makedirs("model", exist_ok=True)

data = pd.read_csv("dataset/loan_data.csv")

X = data[["Income", "LoanAmount", "CreditScore"]]
y = data["Approved"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

model = DecisionTreeClassifier()
model.fit(X_train, y_train)

joblib.dump(model, "model/loan_model.pkl")

print("Model saved successfully!")