import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


from data_stream import generate_transaction
from model import calculate_fraud_score
from aml_rules import apply_aml_rules

def process_transactions(n=3):
    results = []

    for _ in range(n):
        txn = generate_transaction()
        score = calculate_fraud_score(txn)
        reasons = apply_aml_rules(txn)

        risk = "Safe"
        if score > 0.7:
            risk = "High Risk"
        elif score > 0.4:
            risk = "Suspicious"

        record = {
            **txn,
            "fraud_score": score,
            "risk": risk,
            "reasons": ", ".join(reasons)
        }

        results.append(record)

    return results
