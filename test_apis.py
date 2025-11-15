#!/usr/bin/env python3
"""
API Connection Test Script
This script tests all the API endpoints to ensure they're working correctly.
"""

import requests
import json
import time
import sys
from typing import Dict, Any

class APITester:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()
        self.test_results = []
        
    def test_endpoint(self, method: str, endpoint: str, data: Dict[str, Any] = None, 
                     headers: Dict[str, str] = None, expected_status: int = 200) -> bool:
        """Test a single API endpoint"""
        url = f"{self.base_url}{endpoint}"
        
        try:
            if method.upper() == "GET":
                response = self.session.get(url, headers=headers)
            elif method.upper() == "POST":
                response = self.session.post(url, json=data, headers=headers)
            elif method.upper() == "PUT":
                response = self.session.put(url, json=data, headers=headers)
            elif method.upper() == "DELETE":
                response = self.session.delete(url, headers=headers)
            else:
                print(f"❌ Unsupported method: {method}")
                return False
            
            success = response.status_code == expected_status
            status_icon = "✅" if success else "❌"
            
            print(f"{status_icon} {method.upper()} {endpoint} - Status: {response.status_code}")
            
            if not success:
                print(f"   Expected: {expected_status}, Got: {response.status_code}")
                if response.text:
                    print(f"   Response: {response.text[:200]}...")
            
            self.test_results.append({
                "method": method,
                "endpoint": endpoint,
                "status_code": response.status_code,
                "expected": expected_status,
                "success": success
            })
            
            return success
            
        except requests.exceptions.RequestException as e:
            print(f"❌ {method.upper()} {endpoint} - Error: {e}")
            self.test_results.append({
                "method": method,
                "endpoint": endpoint,
                "status_code": None,
                "expected": expected_status,
                "success": False,
                "error": str(e)
            })
            return False
    
    def test_health_endpoint(self):
        """Test the health check endpoint"""
        print("\n🏥 Testing Health Endpoint...")
        return self.test_endpoint("GET", "/api/health")
    
    def test_auth_endpoints(self):
        """Test authentication endpoints"""
        print("\n🔐 Testing Authentication Endpoints...")
        
        # Test registration
        register_data = {
            "email": "test@example.com",
            "password": "testpassword123",
            "tenant_id": "test-tenant",
            "role": "sme_user"
        }
        self.test_endpoint("POST", "/api/auth/register", data=register_data)
        
        # Test login
        login_data = {
            "email": "test@example.com",
            "password": "testpassword123"
        }
        response = self.session.post(f"{self.base_url}/api/auth/login", json=login_data)
        
        if response.status_code == 200:
            auth_data = response.json()
            if auth_data.get("success") and "token" in auth_data:
                token = auth_data["token"]
                headers = {"X-Auth-Token": token, "X-Role": "sme_user"}
                
                # Test authenticated endpoint
                self.test_endpoint("GET", "/api/auth/me", headers=headers)
                return headers
            else:
                print("❌ Login failed - no token received")
        else:
            print(f"❌ Login failed with status: {response.status_code}")
        
        return None
    
    def test_dashboard_endpoints(self, headers: Dict[str, str] = None):
        """Test dashboard-related endpoints"""
        print("\n📊 Testing Dashboard Endpoints...")
        
        self.test_endpoint("GET", "/api/dashboard/stats", headers=headers)
        self.test_endpoint("GET", "/api/vulnerabilities/scan", headers=headers)
        self.test_endpoint("GET", "/api/network/monitoring", headers=headers)
        self.test_endpoint("GET", "/api/data/protection/status", headers=headers)
    
    def test_ml_endpoints(self, headers: Dict[str, str] = None):
        """Test ML-related endpoints"""
        print("\n🤖 Testing ML Endpoints...")
        
        # Test ML anomaly detection
        anomaly_data = {
            "data": [1, 2, 3, 4, 5, 100],  # 100 is an anomaly
            "threshold": 0.8
        }
        self.test_endpoint("POST", "/api/ml/anomaly/detect", data=anomaly_data, headers=headers)
        
        # Test ML models status
        self.test_endpoint("GET", "/api/ml/models/status", headers=headers)
        
        # Test ML insights
        self.test_endpoint("GET", "/api/ml/insights", headers=headers)
    
    def test_security_endpoints(self, headers: Dict[str, str] = None):
        """Test security-related endpoints"""
        print("\n🛡️ Testing Security Endpoints...")
        
        # Test threat analysis
        threat_data = {
            "threat_type": "malware",
            "severity": "high",
            "source_ip": "192.168.1.100",
            "target_ip": "10.0.0.5"
        }
        self.test_endpoint("POST", "/api/threats/analyze", data=threat_data, headers=headers)
        
        # Test advanced threat detection
        self.test_endpoint("POST", "/api/advanced/zero-day/detect", data=threat_data, headers=headers)
        
        # Test vulnerability prioritization
        vuln_data = {
            "vulnerabilities": [
                {"id": "vuln-1", "severity": "critical", "cvss": 9.8},
                {"id": "vuln-2", "severity": "high", "cvss": 7.5}
            ]
        }
        self.test_endpoint("POST", "/api/vulnerabilities/prioritize", data=vuln_data, headers=headers)
    
    def test_automation_endpoints(self, headers: Dict[str, str] = None):
        """Test automation-related endpoints"""
        print("\n⚙️ Testing Automation Endpoints...")
        
        # Test automation summary
        self.test_endpoint("GET", "/api/automation/summary", headers=headers)
        
        # Test automation rules
        self.test_endpoint("GET", "/api/automation/rules", headers=headers)
        
        # Test cost optimization
        self.test_endpoint("GET", "/api/cost-optimization/budget-status", headers=headers)
    
    def test_cloud_endpoints(self, headers: Dict[str, str] = None):
        """Test cloud security endpoints"""
        print("\n☁️ Testing Cloud Security Endpoints...")
        
        # Test cloud assets
        self.test_endpoint("GET", "/api/cloud/assets", headers=headers)
        
        # Test cloud posture scan
        self.test_endpoint("POST", "/api/cloud/posture/scan", headers=headers)
        
        # Test WAF rules
        self.test_endpoint("GET", "/api/cloud/app/waf/rules", headers=headers)
    
    def test_websocket_connection(self):
        """Test WebSocket connection"""
        print("\n🔌 Testing WebSocket Connection...")
        try:
            import websocket
            
            def on_message(ws, message):
                print(f"✅ WebSocket message received: {message[:100]}...")
                ws.close()
            
            def on_error(ws, error):
                print(f"❌ WebSocket error: {error}")
            
            def on_close(ws, close_status_code, close_msg):
                print("✅ WebSocket connection closed")
            
            def on_open(ws):
                print("✅ WebSocket connection opened")
            
            ws_url = self.base_url.replace("http", "ws") + "/ws"
            ws = websocket.WebSocketApp(ws_url,
                                      on_open=on_open,
                                      on_message=on_message,
                                      on_error=on_error,
                                      on_close=on_close)
            
            # Run for 5 seconds
            ws.run_forever(timeout=5)
            return True
            
        except ImportError:
            print("⚠️ WebSocket testing requires 'websocket-client' package")
            return False
        except Exception as e:
            print(f"❌ WebSocket test failed: {e}")
            return False
    
    def run_all_tests(self):
        """Run all API tests"""
        print("🧪 Starting API Connection Tests")
        print("=" * 50)
        
        # Test health endpoint first
        if not self.test_health_endpoint():
            print("❌ Health check failed. Is the server running?")
            return False
        
        # Test authentication
        headers = self.test_auth_endpoints()
        
        # Test other endpoints
        self.test_dashboard_endpoints(headers)
        self.test_ml_endpoints(headers)
        self.test_security_endpoints(headers)
        self.test_automation_endpoints(headers)
        self.test_cloud_endpoints(headers)
        
        # Test WebSocket
        self.test_websocket_connection()
        
        # Print summary
        self.print_summary()
        
        return True
    
    def print_summary(self):
        """Print test summary"""
        print("\n📋 Test Summary")
        print("=" * 50)
        
        total_tests = len(self.test_results)
        successful_tests = sum(1 for result in self.test_results if result["success"])
        failed_tests = total_tests - successful_tests
        
        print(f"Total Tests: {total_tests}")
        print(f"✅ Successful: {successful_tests}")
        print(f"❌ Failed: {failed_tests}")
        print(f"Success Rate: {(successful_tests/total_tests)*100:.1f}%")
        
        if failed_tests > 0:
            print("\n❌ Failed Tests:")
            for result in self.test_results:
                if not result["success"]:
                    print(f"  - {result['method'].upper()} {result['endpoint']}")
                    if "error" in result:
                        print(f"    Error: {result['error']}")

def main():
    """Main test function"""
    if len(sys.argv) > 1:
        base_url = sys.argv[1]
    else:
        base_url = "http://localhost:8000"
    
    print(f"Testing APIs at: {base_url}")
    
    tester = APITester(base_url)
    success = tester.run_all_tests()
    
    if success:
        print("\n🎉 All tests completed!")
    else:
        print("\n💥 Some tests failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()

