# Realtime AI Fraud Detection System

This project is a real-time AI based fraud detection system.  
It checks financial transactions and tells whether they are **Safe**, **Suspicious**, or **High Risk**.

It also gives simple reasons like:
- High amount
- New account
- Unusual time
- Many transactions in short time

This is similar to how banks and fintech companies detect fraud.

---

## Features
- Live transaction generation  
- Fraud risk score  
- AML rule based explanation  
- Live dashboard using Streamlit  

---

## How it works
1. System generates a transaction  
2. AI model calculates fraud score  
3. AML rules check for risky behavior  
4. Result is shown on dashboard  

---

## Technology used
- Python  
- Streamlit  
- Pandas  

---

## How to run

```bash
pip install -r requirements.txt
streamlit run app.py
