#!/usr/bin/env python
import subprocess
import sys
import time
import requests
import json

# Start uvicorn
proc = subprocess.Popen(
    [sys.executable, '-m', 'uvicorn', 'app:app', '--port', '8001'],
    cwd=r'C:\Users\Swift GO14\OneDrive\Desktop\Neeschal.py\CreditLens\backend',
    stdout=subprocess.PIPE, stderr=subprocess.PIPE
)

# Wait for server to start
time.sleep(3)

# Test the prediction endpoint
try:
    response = requests.post(
        'http://127.0.0.1:8001/predict',
        json={
            'age': 35,
            'monthly_income': 65000,
            'loan_amount': 500000,
            'existing_debt': 150000,
            'employment_years': 3,
            'credit_history': 'Fair',
            'loan_duration': 24
        }
    )
    print('Status code:', response.status_code)
    print('Response:', response.json())
except Exception as e:
    print('Error:', e)

# Keep server running - don't kill the process
print("\nServer test completed. Server process running in background.")