import hashlib
import json
import random
from pathlib import Path
from typing import TypedDict

import cryptocode

DATA_DIRECTORY = Path("./data")
PASSWORD_PATH = DATA_DIRECTORY / "password"
STORAGE_PATH = DATA_DIRECTORY / "storage"

DATA_DIRECTORY.mkdir(parents=True, exist_ok=True)


class NoPasswordSetError(Exception):
    """No password is currently set."""


class WrongPasswordError(Exception):
    """The given password is wrong."""


class PasswordEntry(TypedDict):
    name: str
    site: str
    username: str
    password: str


def set_password(password: str) -> None:
    try:
        salt = PASSWORD_PATH.read_bytes().split(b"\n", maxsplit=1)[0]
    except FileNotFoundError:
        salt = random.randbytes(16)  # noqa: S311

    m = hashlib.sha256()
    m.update(password.encode())
    m.update(salt)
    PASSWORD_PATH.write_bytes(salt + b"\n" + m.digest())
    STORAGE_PATH.unlink(missing_ok=True)

def has_password() -> bool:
    return PASSWORD_PATH.exists()

def check_password(password: str) -> bool:
    try:
        salt, stored_password = PASSWORD_PATH.read_bytes().split(b"\n", maxsplit=1)
    except FileNotFoundError:
        raise NoPasswordSetError from None

    m = hashlib.sha256()
    m.update(password.encode())
    m.update(salt)
    return m.digest() == stored_password


def save(data: list[PasswordEntry], password: str) -> None:
    serialized_data = json.dumps(data)
    STORAGE_PATH.write_text(cryptocode.encrypt(serialized_data, password))


def load(password: str) -> list[PasswordEntry]:
    if not check_password(password):
        raise WrongPasswordError

    try:
        encrypted_data = STORAGE_PATH.read_text()
    except FileNotFoundError:
        return []

    return json.loads(cryptocode.decrypt(encrypted_data, password))
