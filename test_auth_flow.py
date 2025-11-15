import requests
import sys

def main():
    # Register a new user
    print("Registering test user...")
    register_data = {
        "email": "test@example.com",
        "password": "password123",
        "tenant_id": "test_tenant",
        "role": "admin"
    }
    
    try:
        # Register
        print(f"Sending registration request: {register_data}")
        register_response = requests.post(
            "http://localhost:8000/api/auth/register",
            json=register_data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Registration Status Code: {register_response.status_code}")
        print(f"Registration Response: {register_response.text}")
        
        if register_response.status_code != 200 or not register_response.json().get('success'):
            print("Registration failed, attempting login with existing credentials...")
        
        # Login with the same credentials
        print("\nAttempting to login...")
        login_data = {
            "email": "test@example.com",
            "password": "password123"
        }
        
        login_response = requests.post(
            "http://localhost:8000/api/auth/login",
            json=login_data,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"\nLogin Status Code: {login_response.status_code}")
        print(f"Login Response: {login_response.text}")
        
        if login_response.status_code == 200:
            result = login_response.json()
            if result.get('success'):
                print("\n✅ Successfully logged in!")
                print(f"Token: {result.get('token')}")
                print(f"Role: {result.get('role')}")
                print(f"Tenant ID: {result.get('tenant_id')}")
                return True
            else:
                print(f"❌ Login failed: {result.get('error')}")
        else:
            print(f"❌ Login request failed with status {login_response.status_code}")
            
    except Exception as e:
        print(f"❌ An error occurred: {str(e)}")
    
    return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
