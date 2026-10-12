import json

from src.model import storage


def add_password(master_password: str, site: str, username: str, password: str):
    if not site or not username or not password:
        raise ValueError("Tous les champs sont obligatoires.")

    entries = storage.load(master_password)
    entries.append({"site": site, "username": username, "password": password})
    storage.save(entries, master_password)


def import_json(master_password: str, file_path):
    with open(file_path, encoding="utf-8") as f:
        data = json.load(f)
    for item in data:
        add_password(
            master_password,
            item.get("site"),
            item.get("username"),
            item.get("password"),
        )
