import requests
import json

# Test login
try:
    response = requests.post(
        "http://localhost:8000/api/auth/login",
        json={"email": "admin@example.com", "password": "admin123"},
        headers={"Content-Type": "application/json"}
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {str(e)}")
