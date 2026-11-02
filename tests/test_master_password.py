import pytest

from model import storage
from model.actions import change_master_password, create_master_password

PASSWORD = "nouveau-mdp"


def setup_function(function):
    storage.PASSWORD_PATH.unlink(missing_ok=True)
    storage.STORAGE_PATH.unlink(missing_ok=True)


def test_create_master_password():
    assert not storage.has_password()
    create_master_password(PASSWORD, PASSWORD)
    assert storage.has_password()
    assert storage.check_password(PASSWORD)


def test_create_master_password_invalid():
    with pytest.raises(ValueError):
        create_master_password("abc", "abc")  
    with pytest.raises(ValueError):
        create_master_password(PASSWORD, "autre-chose")
    assert not storage.has_password()


def test_create_master_password_already_exists():
    storage.set_password(PASSWORD)
    with pytest.raises(ValueError):
        create_master_password("autre-mdp", "autre-mdp")


def test_change_master_password_keeps_entries():
    entries = [{"name": "GitHub", "site": "github.com", "username": "moi", "password": "secret"}]
    storage.set_password(PASSWORD)
    storage.save(entries, PASSWORD)

    change_master_password(PASSWORD, "autre-mdp", "autre-mdp")

    assert storage.check_password("autre-mdp")
    assert not storage.check_password(PASSWORD)
    assert storage.load("autre-mdp") == entries


def test_change_master_password_invalid():
    storage.set_password(PASSWORD)
    with pytest.raises(ValueError):
        change_master_password("mauvais-mdp", "autre-mdp", "autre-mdp")
    with pytest.raises(ValueError):
        change_master_password(PASSWORD, "abc", "abc")
    with pytest.raises(ValueError):
        change_master_password(PASSWORD, "autre-mdp", "autre-chose")
    assert storage.check_password(PASSWORD)
