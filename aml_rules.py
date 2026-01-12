def apply_aml_rules(txn):
    reasons = []

    if txn["amount"] > 50000:
        reasons.append("High transaction amount")
    if txn["txn_count_1hr"] > 8:
        reasons.append("Rapid multiple transactions")
    if txn["is_new_account"]:
        reasons.append("New account")
    if txn["hour"] < 5:
        reasons.append("Transaction at unusual time")

    return reasons
