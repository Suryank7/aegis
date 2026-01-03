import json
import time
import random
import os
from faker import Faker
from datetime import datetime

fake = Faker()

# Configuration
OUTPUT_FILE = "transactions.jsonl"
INTERVAL = 0.5  # Seconds between transactions

def generate_transaction():
    """Generates a random transaction, occasionally injecting fraud."""
    is_fraud = random.random() < 0.10  # 10% chance of suspicious activity
    
    txn = {
        "transaction_id": fake.uuid4(),
        "timestamp": datetime.now().isoformat(),
        "amount": round(random.uniform(10.0, 5000.0), 2),
        "currency": "USD",
        "sender_id": fake.iban(),
        "receiver_id": fake.iban(),
        "location": fake.city(),
        "description": "General transfer"
    }

    # Inject fraud patterns
    if is_fraud:
        fraud_type = random.choice(["structuring", "high_value", "sanctioned_country"])
        if fraud_type == "high_value":
            txn["amount"] = round(random.uniform(15000.0, 50000.0), 2)
            txn["description"] = "Consulting Services - Urgent"
        elif fraud_type == "sanctioned_country":
            txn["location"] = "Pyongyang"
            txn["description"] = "Import/Export fee"
        elif fraud_type == "structuring":
            # Just mark it here, in reality would need sequence. 
            # For this simple gen, we just make it look normal but tag it internally if we wanted labeled data
            # But the system is unsupervised/rule-based, so we rely on the values.
            txn["amount"] = 9900.00 # Just under 10k limit
    
    return txn

def main():
    print(f"Starting stream generation to {OUTPUT_FILE}...")
    # Clear file or append? Pathway handles growing files well.
    # Let's verify directory exists
    
    try:
        while True:
            txn = generate_transaction()
            with open(OUTPUT_FILE, "a") as f:
                f.write(json.dumps(txn) + "\n")
            
            print(f"Generated: {txn['transaction_id']} - ${txn['amount']}")
            time.sleep(INTERVAL)
    except KeyboardInterrupt:
        print("Stopping stream.")

if __name__ == "__main__":
    main()
