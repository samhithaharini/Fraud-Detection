from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("bank_fraud_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    description = request.form["description"]
    debit = float(request.form["debit"])
    credit = float(request.form["credit"])
    balance = float(request.form["balance"])

    suspicious_words = ["lottery", "win", "refund", "transfer", "foreign", "crypto", "unknown"]
    desc_flag = 1 if any(word in description.lower() for word in suspicious_words) else 0

    high_debit_flag = 1 if debit > 50000 else 0
    balance_drop_flag = 1 if balance < 1000 else 0

    input_df = pd.DataFrame([{
        "Description": description,
        "Debit": debit,
        "Credit": credit,
        "Balance": balance,
        "desc_flag": desc_flag,
        "high_debit_flag": high_debit_flag,
        "balance_drop_flag": balance_drop_flag
    }])

    prediction = model.predict(input_df)[0]

    result = "⚠️ Fraudulent Transaction" if prediction == 1 else "✔ Legitimate Transaction"

    return render_template("index.html", prediction_text=result)

if __name__ == "__main__":
    app.run(debug=True)
