import json

import pytest

from src.model import storage
from src.model.actions import add_password, delete_password, import_json

TEST_PASSWORD = "test"


def setup_function(function):
    # Clear entries before each test
    storage.set_password(TEST_PASSWORD)


def test_add_password_valid():
    add_password(TEST_PASSWORD, "GitHub", "github.com", "user1", "pass123")
    entries = storage.load(TEST_PASSWORD)
    assert len(entries) == 1
    assert entries[0]["site"] == "github.com"


def test_add_password_missing_fields():
    with pytest.raises(ValueError):
        add_password(TEST_PASSWORD, "GitHub", "", "user1", "pass123")
    with pytest.raises(ValueError):
        add_password(TEST_PASSWORD, "GitHub", "github.com", "", "pass123")
    with pytest.raises(ValueError):
        add_password(TEST_PASSWORD, "GitHub", "github.com", "user1", "")


def test_delete_password():
    add_password(TEST_PASSWORD, "GitHub", "github.com", "user1", "pass123")
    entry = storage.load(TEST_PASSWORD)[0]

    delete_password(TEST_PASSWORD, entry)

    assert storage.load(TEST_PASSWORD) == []


def test_import_json(tmp_path):
    # Create a temporary JSON file for testing
    test_data = [
        {"site": "github.com", "username": "user1", "password": "pass123"},
        {"site": "gitlab.com", "username": "user2", "password": "pass456"},
    ]

    test_file = tmp_path / "test_data.json"

    with open(test_file, "w", encoding="utf-8") as f:
        json.dump(test_data, f)

    import_json(TEST_PASSWORD, test_file)
    entries = storage.load(TEST_PASSWORD)
    assert len(entries) == 2


def test_import_json_invalid_file(tmp_path):
    # Create a temporary invalid JSON file for testing
    test_file = tmp_path / "invalid_data.json"

    with open(test_file, "w", encoding="utf-8") as f:
        f.write("This is not a valid JSON")

    with pytest.raises(json.JSONDecodeError):
        import_json(TEST_PASSWORD, test_file)
