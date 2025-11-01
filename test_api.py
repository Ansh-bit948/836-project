"""
Test script for the Auditory Cognitive Assessment API
"""

import requests
import json

# API base URL
BASE_URL = "http://localhost:8000"

# Sample participant data
sample_data = {
    "participantId": "P123456",
    "timestamp": "2025-10-30T12:34:56.000Z",
    "demographics": {
        "age": 67,
        "sex": "female",
        "educationYears": 14
    },
    "features": {
        "TonePair_accuracy": 0.83,
        "TonePair_mean_rt_ms": 540.2,
        "TonePair_trials": 6,
        "Oddball_accuracy": 0.78,
        "Oddball_mean_rt_ms": 610.7,
        "Oddball_trials": 3,
        "MelodyMemory_accuracy": 0.65,
        "MelodyMemory_mean_rt_ms": 800.4,
        "MelodyMemory_trials": 3,
        "age": 67,
        "educationYears": 14
    },
    "rawTrials": [
        {
            "task": "TonePair",
            "correct": True,
            "rtMs": 510.3,
            "presented": {"f1": 1000, "f2": 1005},
            "choice": "Different",
            "deltaHz": 5
        },
        {
            "task": "TonePair",
            "correct": False,
            "rtMs": 610.8,
            "presented": {"f1": 1000, "f2": 1001},
            "choice": "Same",
            "deltaHz": 1
        },
        {
            "task": "Oddball",
            "correct": True,
            "rtMs": 702.1,
            "presented": [1000, 1000, 1200, 1000, 1000],
            "reportedIndex": 3
        },
        {
            "task": "MelodyMemory",
            "correct": False,
            "rtMs": 1240.6,
            "length": 4,
            "recalledCount": 2
        }
    ]
}

def test_health_check():
    """Test the health check endpoint"""
    print("\n=== Testing Health Check ===")
    try:
        response = requests.get(f"{BASE_URL}/api/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_assess_endpoint():
    """Test the assess endpoint"""
    print("\n=== Testing Assessment Endpoint ===")
    try:
        response = requests.post(
            f"{BASE_URL}/api/assess",
            json=sample_data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_save_endpoint():
    """Test the save endpoint"""
    print("\n=== Testing Save Endpoint ===")
    try:
        # First get assessment
        assess_response = requests.post(
            f"{BASE_URL}/api/assess",
            json=sample_data,
            headers={"Content-Type": "application/json"}
        )
        
        if assess_response.status_code == 200:
            save_data = {
                "participant": sample_data,
                "assessment": assess_response.json()
            }
            
            response = requests.post(
                f"{BASE_URL}/api/save",
                json=save_data,
                headers={"Content-Type": "application/json"}
            )
            print(f"Status Code: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            return response.status_code == 200
        else:
            print("Failed to get assessment for save test")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_different_scenarios():
    """Test different participant scenarios"""
    print("\n=== Testing Different Scenarios ===")
    
    scenarios = [
        {
            "name": "Low Risk - Young, High Performance",
            "data": {
                **sample_data,
                "demographics": {"age": 45, "sex": "male", "educationYears": 16},
                "features": {
                    **sample_data["features"],
                    "TonePair_accuracy": 0.95,
                    "Oddball_accuracy": 0.92,
                    "MelodyMemory_accuracy": 0.88,
                    "age": 45,
                    "educationYears": 16
                }
            }
        },
        {
            "name": "High Risk - Older, Low Performance",
            "data": {
                **sample_data,
                "demographics": {"age": 78, "sex": "female", "educationYears": 10},
                "features": {
                    **sample_data["features"],
                    "TonePair_accuracy": 0.55,
                    "Oddball_accuracy": 0.60,
                    "MelodyMemory_accuracy": 0.45,
                    "TonePair_mean_rt_ms": 850.0,
                    "Oddball_mean_rt_ms": 920.0,
                    "MelodyMemory_mean_rt_ms": 1200.0,
                    "age": 78,
                    "educationYears": 10
                }
            }
        }
    ]
    
    for scenario in scenarios:
        print(f"\n--- {scenario['name']} ---")
        try:
            response = requests.post(
                f"{BASE_URL}/api/assess",
                json=scenario["data"],
                headers={"Content-Type": "application/json"}
            )
            if response.status_code == 200:
                result = response.json()
                print(f"Risk Score: {result['risk_score_0_10']}")
                print(f"Probability: {result['probability']}")
                print(f"Recommendation: {result['details']['recommended_followup'][:100]}...")
            else:
                print(f"Error: {response.status_code}")
        except Exception as e:
            print(f"Error: {e}")

def main():
    """Run all tests"""
    print("=" * 60)
    print("Auditory Cognitive Assessment API Test Suite")
    print("=" * 60)
    
    # Check if API is running
    print("\nChecking if API is running...")
    try:
        response = requests.get(BASE_URL, timeout=2)
        print("✓ API is running")
    except:
        print("✗ API is not running. Please start it with: python backend_api.py")
        return
    
    # Run tests
    results = {
        "Health Check": test_health_check(),
        "Assessment": test_assess_endpoint(),
        "Save": test_save_endpoint(),
    }
    
    # Test scenarios
    test_different_scenarios()
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    for test_name, passed in results.items():
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{test_name}: {status}")
    
    all_passed = all(results.values())
    print("\n" + ("All tests passed! ✓" if all_passed else "Some tests failed ✗"))

if __name__ == "__main__":
    main()
