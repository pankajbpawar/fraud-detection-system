import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
import pandas as pd
import time
from fraud_engine import process_transactions

st.set_page_config(page_title="AI Fraud Detection", layout="wide")
st.title("💳 Realtime AI Fraud Detection System")

# Create persistent storage
if "data" not in st.session_state:
    st.session_state.data = []

# Generate new transactions each refresh
new_data = process_transactions(5)
st.session_state.data.extend(new_data)

df = pd.DataFrame(st.session_state.data)

col1, col2, col3 = st.columns(3)
col1.metric("Total Transactions", len(df))
col2.metric("High Risk", len(df[df["risk"] == "High Risk"]))
col3.metric("Suspicious", len(df[df["risk"] == "Suspicious"]))

st.dataframe(df.tail(25), use_container_width=True)

# Auto refresh
time.sleep(1)
st.session_state["rerun"] = True

