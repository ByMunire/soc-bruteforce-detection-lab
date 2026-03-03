import csv
from collections import defaultdict

threshold = 10
failed_attempts = defaultdict(int)

with open("sample_logs.csv", "r") as file:
    reader = csv.DictReader(file)
    
    for row in reader:
        if row["status"] == "FAILED":
            key = (row["username"], row["source_ip"])
            failed_attempts[key] += 1

for key, count in failed_attempts.items():
    if count > threshold:
        print("[ALERT] Possible brute force detected:")
        print("User:", key[0])
        print("Source IP:", key[1])
        print("Failed Attempts:", count)