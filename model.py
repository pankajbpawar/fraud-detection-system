def calculate_fraud_score(txn):
    score = 0.0

    # High amount
    if txn["amount"] > 50000:
        score += 0.4

    # New account
    if txn["is_new_account"] == 1:
        score += 0.2

    # Unusual hour
    if txn["hour"] < 5:
        score += 0.2

    # Rapid transactions
    if txn["txn_count_1hr"] > 8:
        score += 0.2

    return round(min(score, 1.0), 2)
