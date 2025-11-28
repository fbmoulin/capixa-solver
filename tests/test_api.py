"""
Simple API test script
Run with: python tests/test_api.py
"""
import requests


def test_api():
    base_url = "http://localhost:8000"

    print("🔍 Testing Capixa Solver API\n")

    # Test root endpoint
    print("1. Testing root endpoint...")
    response = requests.get(f"{base_url}/")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}\n")

    # Test health check
    print("2. Testing health check...")
    response = requests.get(f"{base_url}/health")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}\n")

    # Test balance
    print("3. Testing balance check...")
    response = requests.get(f"{base_url}/balance")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print(f"   Response: {response.json()}\n")
    else:
        print(f"   Error: {response.text}\n")

    # Test hCaptcha solving (demo)
    print("4. Testing hCaptcha solving (demo)...")
    response = requests.post(
        f"{base_url}/solve/hcaptcha",
        json={
            "sitekey": "b4c45857-0e23-48e6-9017-e28fff99ffb2",
            "url": "https://nopecha.com/demo/hcaptcha#easy"
        }
    )
    print(f"   Status: {response.status_code}")
    result = response.json()
    print(f"   Success: {result.get('success')}")
    if result.get('success'):
        print(f"   Token: {result.get('token')[:50]}...")
    else:
        print(f"   Error: {result.get('error')}")

    print("\n✅ Tests completed!")


if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to API. Make sure it's running on http://localhost:8000")
    except Exception as e:
        print(f"❌ Error: {e}")
