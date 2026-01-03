import json
import time
import os
import sys

# Init AI
try:
    from ai_manager import AIManager
    ai_engine = AIManager()
except ImportError:
    ai_engine = None

# Windows compatibility mode since Pathway is Linux/WSL only
# We will simulate the streaming engine using Python.

DATA_DIR = "./regulatory_docs"
INPUT_FILE = "transactions.jsonl"
OUTPUT_FILE = "output_stream.jsonl"

def follow(thefile):
    thefile.seek(0, 2)
    while True:
        line = thefile.readline()
        if not line:
            time.sleep(0.1)
            continue
        yield line

def check_fraud(txn):
    amount = txn.get("amount", 0)
    location = txn.get("location", "")
    description = txn.get("description", "")
    
    reasons = []
    if amount > 10000:
        reasons.append(f"High Value Transaction (${amount}) exceeds threshold")
    if location in ["Pyongyang", "Tehran", "North Korea", "Iran"]:
        reasons.append(f"Sanctioned Jurisdiction violation: {location}")
    if "Urgent" in description and amount > 5000:
            reasons.append("Suspicious: 'Urgent' high-value transfer")
    
    return "; ".join(reasons) if reasons else None

def main():
    print("Starting Aegis Engine (Windows Compatibility Mode)...")
    
    # Ensure output file exists
    if not os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, "w") as f:
            pass
            
    try:
        # We need to read from start or tail? Let's read from tail to be "live".
        # But for demo if file exists, maybe process all?
        # Let's process new lines.
        
        while not os.path.exists(INPUT_FILE):
            print("Waiting for stream generator...")
            time.sleep(1)
            
        with open(INPUT_FILE, "r") as logfile:
             # Process existing lines first?
            logfile.seek(0) # Start from beginning for the demo to show data
            
            with open(OUTPUT_FILE, "a") as outfile:
                for line in follow(logfile):
                    if not line.strip(): continue
                    try:
                        txn = json.loads(line)
                        reason = check_fraud(txn)
                        
                        txn["fraud_reason"] = reason
                        txn["is_flagged"] = reason is not None
                        if txn["is_flagged"]:
                            if ai_engine:
                                txn["rag_explanation"] = ai_engine.generate_rag_explanation(txn, reason)
                            else:
                                txn["rag_explanation"] = f"Rule Violation: {reason}. (AI unavailable)"
                        else:
                            txn["rag_explanation"] = None
                            
                        outfile.write(json.dumps(txn) + "\n")
                        outfile.flush()
                        
                        if txn["is_flagged"]:
                            print(f"FRAUD DETECTED: {txn['transaction_id']}")
                    except Exception as e:
                        print(f"Error processing line: {e}")
                        
    except KeyboardInterrupt:
        print("Stopping engine.")

if __name__ == "__main__":
    main()
