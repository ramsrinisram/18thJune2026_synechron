import pytest


def test_get_status(before_each_test):
    """Test GET request to /status endpoint"""
    request = before_each_test
    
    # Make a GET request to the /status endpoint
    response = request.get("/status")
    
    # Assert that the response status is 200
    assert response.status == 200, f"Expected status 200, got {response.status}"
    
    # Parse the response JSON
    status = response.json()
    
    # Print the response for verification
    print(f"Status: {status}")
    print(f"Status Code: {response.status}")
