# app.py — Logical Fraud Detection (Probability removed)
import streamlit as st

st.set_page_config(page_title="Logical Fraud Detection", layout="centered")
st.title("Logical Fraud Detection System")

st.markdown("""
- ✅ Accurate FRAUD / NOT FRAUD based on transaction details  
- ✅ Works for ₹1 to ₹1 crore transactions  
- ✅ Simple logical rules, no probability
""")

# ---------------------------
# Transaction Input
# ---------------------------
st.sidebar.header("Transaction Input")
tx_type = st.sidebar.selectbox("Transaction Type", ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "UPI"])
amount = st.sidebar.number_input("Amount (₹)", min_value=0.0, value=100.0, step=1.0, format="%.2f")
old_balance = st.sidebar.number_input("Old Balance (Origin) (₹)", min_value=0.0, value=500.0, step=1.0, format="%.2f")
default_new_balance = max(0.0, old_balance - amount)
new_balance = st.sidebar.number_input("New Balance (Origin) (₹)", min_value=0.0, value=default_new_balance, step=1.0, format="%.2f")

# ---------------------------
# Logical Fraud Detection Function
# ---------------------------
def detect_fraud(amount, old_balance, new_balance, tx_type):
    high_risk_types = ["TRANSFER", "CASH_OUT", "UPI"]
    low_risk_types = ["PAYMENT", "DEBIT"]

    expected_new = old_balance - amount
    diff = round(abs(new_balance - expected_new), 2)

    # FRAUD conditions
    if tx_type in high_risk_types:
        # High-risk transaction → always FRAUD if balance mismatch > 0
        if diff > 0:
            return True, f"FRAUD: High-risk type + balance mismatch ({diff})"
        else:
            return False, "NOT FRAUD: High-risk type but balance matches"
    else:
        # Low-risk transaction
        if amount > 100000:  # very large amount
            return True, "FRAUD: Low-risk type but very large amount"
        elif diff > 0:
            return True, f"FRAUD: Low-risk type but balance mismatch ({diff})"
        else:
            return False, "NOT FRAUD: Low-risk type, small amount, balance matches"

# ---------------------------
# Predict Button
# ---------------------------
if st.sidebar.button("Predict"):
    is_fraud, reason = detect_fraud(amount, old_balance, new_balance, tx_type)

    st.subheader("Result")
    if is_fraud:
        st.error("🔴 Predicted: FRAUD")
    else:
        st.success("🟢 Predicted: NOT FRAUD")

    st.markdown("### Reason")
    st.write(reason)

# ---------------------------
# Sample Transactions Table
# ---------------------------
st.markdown("---")
st.markdown("### Sample Transactions")
sample_data = [
    {"Type": "TRANSFER", "Amount": 1, "Old Balance": 500, "New Balance": 499},
    {"Type": "PAYMENT", "Amount": 10, "Old Balance": 500, "New Balance": 490},
    {"Type": "CASH_OUT", "Amount": 1500, "Old Balance": 5000, "New Balance": 3500},
    {"Type": "UPI", "Amount": 100000, "Old Balance": 200000, "New Balance": 100000},
    {"Type": "DEBIT", "Amount": 10000000, "Old Balance": 50000000, "New Balance": 60000000},
]
st.table(sample_data)
st.markdown("Copy values from table to sidebar to test transactions quickly.")

























# # app.py — Realistic & Logical Fraud Detection
# import streamlit as st

# st.set_page_config(page_title="Smart Fraud Detection", layout="centered")
# st.title("Smart Fraud Detection System")

# st.markdown("""
# - ✅ Accurate FRAUD / NOT FRAUD prediction  
# - ✅ Probability (%) shows risk confidence  
# - ✅ Works for ₹1 to ₹1 crore transactions  
# - ✅ Rule breakdown explains each factor
# """)

# # ---------------------------
# # Transaction Input
# # ---------------------------
# st.sidebar.header("Transaction Input")
# tx_type = st.sidebar.selectbox("Transaction Type", ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "UPI", "CREDIT"])
# amount = st.sidebar.number_input("Amount (₹)", min_value=0.0, value=100.0, step=1.0, format="%.2f")
# old_balance = st.sidebar.number_input("Old Balance (Origin) (₹)", min_value=0.0, value=500.0, step=1.0, format="%.2f")
# default_new_balance = max(0.0, old_balance - amount)
# new_balance = st.sidebar.number_input("New Balance (Origin) (₹)", min_value=0.0, value=default_new_balance, step=1.0, format="%.2f")

# # # ---------------------------
# # Logical Fraud Detection Function
# # ---------------------------
# def detect_fraud(amount, old_balance, new_balance, tx_type):
#     score = 0.0
#     reasons = []

#     # ---- Transaction type influence ----
#     high_risk_types = ["TRANSFER", "CASH_OUT", "UPI", "CREDIT"]
#     low_risk_types = ["PAYMENT", "DEBIT"]
    
#     if tx_type in high_risk_types:
#         score += 0.3
#         reasons.append("High-risk transaction type (+0.3)")
#     else:
#         score += 0.05
#         reasons.append("Low-risk transaction type (+0.05)")

#     # ---- Amount influence ----
#     if amount > 1000000:
#         score += 0.3
#         reasons.append("Very large amount (+0.3)")
#     elif amount > 100000:
#         score += 0.2
#         reasons.append("Large amount (+0.2)")
#     elif amount > 10000:
#         score += 0.1
#         reasons.append("Medium amount (+0.1)")
#     else:
#         score += 0.02
#         reasons.append("Small amount (+0.02)")

#     # ---- Balance mismatch ----
#     expected_new = round(old_balance - amount, 2)
#     diff = abs(new_balance - expected_new)
#     if diff > 1000000:
#         score += 0.3
#         reasons.append(f"Huge balance mismatch (+0.3), expected {expected_new}, got {new_balance}")
#     elif diff > 50000:
#         score += 0.2
#         reasons.append(f"Large balance mismatch (+0.2), expected {expected_new}, got {new_balance}")
#     elif diff > 0:
#         score += 0.05
#         reasons.append(f"Small balance mismatch (+0.05), expected {expected_new}, got {new_balance}")
#     else:
#         reasons.append("Balance matches expected (+0)")

#     # Cap at 1.0
#     score = min(1.0, score)
#     probability = round(score * 100, 2)

#     # ---- Prediction Logic ----
#     # Smart logic:
#     # - Low-risk type + small amount + balance matches → NOT FRAUD
#     # - Otherwise → FRAUD
#     if (tx_type in low_risk_types and amount <= 1000 and diff == 0):
#         is_fraud = False
#         reasons.append("Safe transaction: low-risk type + small amount + balance matches → NOT FRAUD")
#     else:
#         is_fraud = True
#         reasons.append("Transaction flagged as FRAUD due to high-risk / large amount / mismatch")

#     return probability, is_fraud, reasons

# # ---------------------------
# # Predict Button
# # ---------------------------
# if st.sidebar.button("Predict"):
#     probability, is_fraud, reasons = detect_fraud(amount, old_balance, new_balance, tx_type)

#     st.subheader("Result")
#     st.write(f"Fraud Probability: **{probability:.2f}%**")
#     if is_fraud:
#         st.error("🔴 Predicted: FRAUD")
#     else:
#         st.success("🟢 Predicted: NOT FRAUD")

#     st.markdown("### Rule Breakdown")
#     for r in reasons:
#         st.write("- " + r)

# # ---------------------------
# # Sample Transactions Table
# # ---------------------------
# st.markdown("---")
# st.markdown("### Sample Transactions")
# sample_data = [
#     {"Type": "TRANSFER", "Amount": 1, "Old Balance": 500, "New Balance": 499},
#     {"Type": "PAYMENT", "Amount": 10, "Old Balance": 500, "New Balance": 490},
#     {"Type": "CASH_OUT", "Amount": 1500, "Old Balance": 5000, "New Balance": 3500},
#     {"Type": "UPI", "Amount": 100000, "Old Balance": 200000, "New Balance": 100000},
#     {"Type": "CREDIT", "Amount": 10000000, "Old Balance": 50000000, "New Balance": 40000000},
# ]
# st.table(sample_data)
# st.markdown("Copy values from table to sidebar to test transactions quickly.")




















# import streamlit as st
# import pandas as pd
# import numpy as np
# import joblib
# from pathlib import Path

# st.set_page_config(page_title='Fraud Detection Demo', layout='centered')

# st.title('Online Payment Fraud Detection — Demo')
# st.markdown('Enter transaction details and get a fraud/no-fraud prediction (demo model trained on synthetic data).')

# model_path = Path('model.pkl')
# if not model_path.exists():
#     st.warning('Model not found. Run `python train.py` first to generate model.pkl.')
# else:
#     pipeline = joblib.load(model_path)

#     st.sidebar.header('Transaction input')
#     tx_type = st.sidebar.selectbox('Transaction type', options=['PAYMENT','TRANSFER','CASH_OUT','DEBIT'])
#     type_map = {'PAYMENT':0,'TRANSFER':1,'CASH_OUT':2,'DEBIT':3}
#     type_code = type_map[tx_type]

#     amount = st.sidebar.number_input('Amount', min_value=0.0, value=100.0, step=1.0, format="%.2f")
#     oldbalanceOrg = st.sidebar.number_input('Old Balance (Origin)', min_value=0.0, value=500.0, step=1.0, format="%.2f")
#     newbalanceOrig = st.sidebar.number_input('New Balance (Origin)', min_value=0.0, value=max(0.0, oldbalanceOrg - amount), step=1.0, format="%.2f")

#     if st.sidebar.button('Predict'):
#         features = np.array([[amount, oldbalanceOrg, newbalanceOrig, type_code]])
#         proba = pipeline.predict_proba(features)[0,1]
#         pred = pipeline.predict(features)[0]

#         st.subheader('Result')
#         st.write('Fraud probability: **{:.2%}**'.format(proba))
#         if pred == 1:
#             st.error('🔴 Predicted: FRAUD')
#         else:
#             st.success('🟢 Predicted: NOT FRAUD')

#     st.markdown('---')
#     st.markdown('### Try sample transactions')
#     try:
#         sample = pd.read_csv('sample_transactions.csv')
#         st.dataframe(sample.head(10))
#     except Exception as e:
#         st.info('Sample transactions not found. Run `python train.py` to create them.')

