import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

user_id = None

def test_create_user():
    global user_id
    payload = {
        "name": "Test User",
        "job": "QA Engineer"
    }
    response = requests.post(f"{BASE_URL}/users", json=payload)
    
    # Validate status code
    assert response.status_code == 201, f"Expected 201 but got {response.status_code}"
    
    data = response.json()
    user_id = data["id"]
    
    print(f"\n✅ User Created!")
    print(f"User ID: {user_id}")
    print(f"Name: {data['name']}")

def test_get_user():
    response = requests.get(f"{BASE_URL}/users/2")
    
    # Validate status code
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    
    data = response.json()
    
    print(f"\n✅ User Details Fetched!")
    print(f"ID: {data['id']}")
    print(f"Name: {data['name']}")
    print(f"Email: {data['email']}")

def test_update_user():
    payload = {
        "name": "Updated User",
        "job": "Senior QA Engineer"
    }
    response = requests.put(f"{BASE_URL}/users/2", json=payload)
    
    # Validate status code
    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"
    
    data = response.json()
    assert data["name"] == "Updated User", "Name not updated!"
    
    print(f"\n✅ User Updated!")
    print(f"Name: {data['name']}")