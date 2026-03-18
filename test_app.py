"""
Simple test script to verify the FastAPI application works correctly.
This can be run to test the basic functionality before deployment.
"""

import requests
import time
import json

# Configuration
BASE_URL = "http://localhost:8000"
TEST_USER = {
    "username": "testuser",
    "email": "test@example.com", 
    "password": "testpassword123"
}

def test_health_check():
    """Test the health check endpoint"""
    print("🔍 Testing health check...")
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("✅ Health check passed")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure it's running on localhost:8000")
        return False

def test_register_user():
    """Test user registration"""
    print("📝 Testing user registration...")
    try:
        response = requests.post(f"{BASE_URL}/auth/register", json=TEST_USER)
        if response.status_code == 200:
            print("✅ User registration successful")
            return True
        else:
            print(f"❌ User registration failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ User registration error: {e}")
        return False

def test_login_user():
    """Test user login"""
    print("🔑 Testing user login...")
    try:
        login_data = {
            "email": TEST_USER["email"],
            "password": TEST_USER["password"]
        }
        response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        if response.status_code == 200:
            token_data = response.json()
            if "access_token" in token_data:
                print("✅ User login successful")
                return token_data["access_token"]
            else:
                print("❌ No access token in response")
                return None
        else:
            print(f"❌ User login failed: {response.status_code}")
            print(f"Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ User login error: {e}")
        return None

def test_create_todo(token):
    """Test creating a todo"""
    print("📝 Testing todo creation...")
    try:
        todo_data = {
            "title": "Test Todo",
            "description": "This is a test todo",
            "priority": "high"
        }
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.post(f"{BASE_URL}/todos/", json=todo_data, headers=headers)
        if response.status_code == 200:
            todo = response.json()
            print(f"✅ Todo created successfully (ID: {todo['id']})")
            return todo["id"]
        else:
            print(f"❌ Todo creation failed: {response.status_code}")
            print(f"Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Todo creation error: {e}")
        return None

def test_get_todos(token):
    """Test getting todos"""
    print("📋 Testing get todos...")
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/todos/", headers=headers)
        if response.status_code == 200:
            todos = response.json()
            print(f"✅ Got {len(todos)} todos")
            return True
        else:
            print(f"❌ Get todos failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Get todos error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting FastAPI Todo App Tests")
    print("=" * 50)
    
    # Test health check first
    if not test_health_check():
        print("❌ Health check failed. Cannot proceed with tests.")
        return
    
    # Test user registration
    if not test_register_user():
        print("❌ User registration failed. Cannot proceed with tests.")
        return
    
    # Test user login
    token = test_login_user()
    if not token:
        print("❌ User login failed. Cannot proceed with tests.")
        return
    
    # Test todo operations
    todo_id = test_create_todo(token)
    if todo_id:
        test_get_todos(token)
    
    print("=" * 50)
    print("🎉 All tests completed!")

if __name__ == "__main__":
    main()