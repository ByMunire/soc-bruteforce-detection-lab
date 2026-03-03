# Brute Force Detection Lab (Python)

## Overview
This project simulates brute force detection by analyzing failed login attempts from sample log data.

## MITRE ATT&CK Mapping
- T1110 – Brute Force  
- Tactic: Credential Access  

## Project Files
- detect_bruteforce.py → Python script for detection logic  
- sample_logs.csv → Sample failed login dataset  

## Detection Logic
If a user receives more than 10 failed login attempts from the same IP address, an alert is generated.

## How to Run
```bash
python detect_bruteforce.py
