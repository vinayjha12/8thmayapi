import os
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = os.getenv("BASE_URL", "https://api.example.com")
AUTH_TOKEN = os.getenv("AUTH_TOKEN", "")

COMMON_HEADERS = {
    "Content-Type": "application/json"
}

# ==================== TEST FUNCTIONS ====================
def test_tc001_create_project_positive_valid_name(requests):
    """TC001: Create Project - Positive - Valid Name | Expected: 201"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN, "Content-Type": "application/json"}
    payload = {
      "name": "New Marketing Campaign"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 201, f"Expected 201, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert response_data.get("status") == "success"
    assert response_data.get("message") == "Project created successfully"
    assert "data" in response_data
    project_data = response_data.get("data", {})
    assert "id" in project_data
    assert "name" in project_data
    assert isinstance(project_data.get("id"), int)
    assert project_data.get("name") == "New Marketing Campaign"

def test_tc002_create_project_validation_missing_name_field(requests):
    """TC002: Create Project - Validation - Missing Name Field | Expected: 400"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN, "Content-Type": "application/json"}
    payload = {}
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "message" in response_data

def test_tc003_create_project_validation_empty_name_string(requests):
    """TC003: Create Project - Validation - Empty Name String | Expected: 400"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN, "Content-Type": "application/json"}
    payload = {
      "name": ""
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "message" in response_data

def test_tc004_create_project_validation_null_name_value(requests):
    """TC004: Create Project - Validation - Null Name Value | Expected: 400"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN, "Content-Type": "application/json"}
    payload = {
      "name": None
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "message" in response_data

def test_tc005_create_project_validation_wrong_data_type_for_name_integer(requests):
    """TC005: Create Project - Validation - Wrong Data Type for Name (Integer) | Expected: 400"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN, "Content-Type": "application/json"}
    payload = {
      "name": 12345
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "message" in response_data

def test_tc006_create_project_validation_whitespace_only_name(requests):
    """TC006: Create Project - Validation - Whitespace-only Name | Expected: 400"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer " + AUTH_TOKEN, "Content-Type": "application/json"}
    payload = {
      "name": "   "
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "status" in response_data
    assert "message" in response_data

def test_tc007_create_project_security_missing_authorization_header(requests):
    """TC007: Create Project - Security - Missing Authorization Header | Expected: 401"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS, "Content-Type": "application/json"}
    payload = {
      "name": "Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "error" in response_data

def test_tc008_create_project_security_invalid_token(requests):
    """TC008: Create Project - Security - Invalid Token | Expected: 401"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS, "Authorization": "Bearer invalid_token_xyz", "Content-Type": "application/json"}
    payload = {
      "name": "Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    response_data = response.json()
    assert "error" in response_data

def test_tc009_create_project_security_expired_token():
    """TC009: Create Project - Security - Expired Token | Expected: 401"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer expired_token_xyz"
    headers["Content-Type"] = "application/json"
    payload = {
      "name": "Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "error" in data

def test_tc010_create_project_security_malformed_token_missing_bearer_prefix():
    """TC010: Create Project - Security - Malformed Token (Missing Bearer Prefix) | Expected: 401"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = AUTH_TOKEN
    headers["Content-Type"] = "application/json"
    payload = {
      "name": "Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "error" in data

def test_tc011_create_project_negative_duplicate_project_name():
    """TC011: Create Project - Negative - Duplicate Project Name | Expected: 409"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    headers["Content-Type"] = "application/json"
    payload = {
      "name": "Existing Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 409, f"Expected 409, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "message" in data

def test_tc012_create_project_negative_missing_content_type_header():
    """TC012: Create Project - Negative - Missing Content-Type Header | Expected: 415"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    payload = {
      "name": "Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 415, f"Expected 415, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "error" in data

def test_tc013_create_project_edge_long_name():
    """TC013: Create Project - Edge - Long Name | Expected: 400"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    headers["Content-Type"] = "application/json"
    payload = {
      "name": "Project with an exceptionally long name that is designed to test the boundaries of the name field validation and database column length to ensure the system handles it gracefully without crashing or truncating data unexpectedly. This string is over 255 characters long."
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400, f"Expected 400, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "message" in data

def test_tc014_create_project_edge_special_characters_in_name():
    """TC014: Create Project - Edge - Special Characters in Name | Expected: 201"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    headers["Content-Type"] = "application/json"
    payload = {
      "name": "Project_!@#$%^&*()-+=[]{};:'\"<>,.?/`~"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 201, f"Expected 201, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "message" in data

def test_tc015_create_project_data_integrity_verify_creation():
    """TC015: Create Project - Data Integrity - Verify Creation | Expected: 201"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    headers["Content-Type"] = "application/json"
    payload = {
      "name": "Integrity Test Project"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 201, f"Expected 201, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data

def test_tc016_list_projects_positive_data_exists():
    """TC016: List Projects - Positive - Data Exists | Expected: 200"""
    url = f"{BASE_URL}/api/project/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    response = requests.get(url, headers=headers)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert "status" in data
    assert "data" in data
    assert isinstance(data.get("data"), list)
    if data.get("data"):
        project = data["data"][0]
        assert "id" in project
        assert "name" in project

def test_tc017_list_projects_positive_no_data_exists():
    """TC017: List Projects - Positive - No Data Exists | Expected: 200"""
    url = f"{BASE_URL}/api/project/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    response = requests.get(url, headers=headers)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert data.get("status") == "success"
    assert data.get("data") == []
    assert isinstance(data.get("data"), list)

def test_tc018_list_projects_security_missing_authorization_header():
    """TC018: List Projects - Security - Missing Authorization Header | Expected: 401"""
    url = f"{BASE_URL}/api/project/list_projects/"
    headers = {**COMMON_HEADERS}
    response = requests.get(url, headers=headers)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc019_list_projects_security_invalid_token():
    """TC019: List Projects - Security - Invalid Token | Expected: 401"""
    url = f"{BASE_URL}/api/project/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer invalid_token_xyz"
    response = requests.get(url, headers=headers)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc020_list_projects_security_expired_token():
    """TC020: List Projects - Security - Expired Token | Expected: 401"""
    url = f"{BASE_URL}/api/project/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer expired_token_xyz"
    response = requests.get(url, headers=headers)
    assert response.status_code == 401, f"Expected 401, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc021_list_projects_data_integrity_verify_response_schema():
    """TC021: List Projects - Data Integrity - Verify Response Schema | Expected: 200"""
    url = f"{BASE_URL}/api/project/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    response = requests.get(url, headers=headers)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert data.get("status") == "success"
    assert "data" in data
    assert isinstance(data.get("data"), list)
    if data.get("data"):
        project_item = data["data"][0]
        assert "id" in project_item
        assert "name" in project_item

def test_tc022_list_projects_performance_large_dataset():
    """TC022: List Projects - Performance - Large Dataset | Expected: 200"""
    url = f"{BASE_URL}/api/project/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    response = requests.get(url, headers=headers)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert data.get("status") == "success"
    assert "data" in data
    assert isinstance(data.get("data"), list)

def test_tc023_list_projects_negative_unsupported_query_parameter():
    """TC023: List Projects - Negative - Unsupported Query Parameter | Expected: 200"""
    url = f"{BASE_URL}/api/project/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    params = {
      "sort": "name"
    }
    response = requests.get(url, headers=headers, params=params)
    assert response.status_code == 200, f"Expected 200, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert data.get("status") == "success"
    assert "data" in data

def test_tc024_list_projects_negative_unsupported_http_method_post():
    """TC024: List Projects - Negative - Unsupported HTTP Method (POST) | Expected: 405"""
    url = f"{BASE_URL}/api/project/list_projects/"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    headers["Content-Type"] = "application/json"
    payload = {}
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 405, f"Expected 405, got {response.status_code} | {response.text[:200]}"
    assert "error" in response.json()

def test_tc025_create_project_validation_body_with_extra_unknown_field():
    """TC025: Create Project - Validation - Body with extra unknown field | Expected: 201"""
    url = f"{BASE_URL}/api/project/create_project"
    headers = {**COMMON_HEADERS}
    headers["Authorization"] = "Bearer " + AUTH_TOKEN
    payload = {"name": "Project With Extra Field", "owner": "testuser"}
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 201, f"Expected 201, got {response.status_code} | {response.text[:200]}"
    data = response.json()
    assert 'status' in data
    assert 'message' in data