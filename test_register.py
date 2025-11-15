import requests
import json

# Test registration
try:
    response = requests.post(
        "http://localhost:8000/api/auth/register",
        json={
            "email": "test@example.com",
            "password": "password123",
            "tenant_id": "test_tenant",
            "role": "admin"
        },
        headers={"Content-Type": "application/json"}
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {str(e)}")
