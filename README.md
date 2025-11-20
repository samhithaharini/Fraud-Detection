## **Bank Transaction Fraud Detection using Decision Tree**

A Machine Learning project that detects fraudulent bank transactions using Decision Tree Classification. This end-to-end solution includes EDA, model training, evaluation, and a Flask web application for real-time fraud prediction.

---

**Project Overview**

Financial fraud is one of the biggest security challenges faced by banks today.

This project uses a Decision Tree Classifier to classify transactions as:

1.Fraudulent

2.Genuine

The model is trained using a custom bank transactions dataset.

---

**Features**

✔️ Data preprocessing & cleaning

✔️ Exploratory Data Analysis (EDA)

✔️ Visualization graphs

✔️ Decision Tree model training

✔️ Model evaluation

✔️ Model saving (bank_fraud_model.pkl)

✔️ Flask frontend (app.py)

✔️ Real-time prediction UI

---

**Machine Learning Workflow**

1.Load dataset (Excel)

2.Remove missing/outlier values

3.Perform EDA

4.Extract features & label

5.Train Decision Tree Classifier

6.Evaluate model

7.Save trained model

8.Integrate with Flask frontend

---

**Model Evaluation**

Accuracy

Confusion Matrix

Fraud vs Non-Fraud visualization

Transaction behavior patterns

---

**Flask App Features**

User inputs transaction details

Backend loads the trained model

Predicts whether the transaction is fraud or genuine

Neat and simple UI

---

**Tech Stack Used**

Python

Flask

Pandas

NumPy

Scikit-Learn

Matplotlib / Seaborn

---

**How to Run**

pip install -r requirements.txt

python app.py
