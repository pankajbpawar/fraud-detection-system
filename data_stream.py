import random

def generate_transaction():
    return {
        "user_id": random.randint(1000, 9999),
        "amount": random.randint(100, 100000),
        "location": random.choice(["Mumbai", "Delhi", "Bangalore", "Dubai"]),
        "hour": random.randint(0, 23),
        "is_new_account": random.choice([0,1]),
        "txn_count_1hr": random.randint(1, 15)
    }
