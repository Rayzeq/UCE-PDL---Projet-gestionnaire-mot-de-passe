import json
import pytest
from mric.actions import add_password, import_json, entries

def setup_function(function):
    # Clear entries before each test
    entries.clear()

def test_add_password_valid():
    add_password("", "user1", "pass123")
    assert len(entries) == 1
    assert entries[0]["site"] == "github.com"

def test_add_password_missing_fields():
    with pytest.raises(ValueError):
        add_password("", "user1", "pass123")
    with pytest.raises(ValueError):
        add_password("github.com", "", "pass123")
    with pytest.raises(ValueError):
        add_password("github.com", "user1", "")

def test_import_json(tmp_path):
    # Create a temporary JSON file for testing
    test_data = [
        {"site": "github.com", "username": "user1", "password": "pass123"},
        {"site": "gitlab.com", "username": "user2", "password": "pass456"}
    ]

    test_file = tmp_path / "test_data.json"
    
    with open(test_file, "w", encoding="utf-8") as f:
        json.dump(test_data, f)
    
    import_json(test_file)
    assert len(entries) == 2

def test_import_json_invalid_file(tmp_path):
    # Create a temporary invalid JSON file for testing
    test_file = tmp_path / "invalid_data.json"
    
    with open(test_file, "w", encoding="utf-8") as f:
        f.write("This is not a valid JSON")
    
    with pytest.raises(json.JSONDecodeError):
        import_json(test_file)