import json

entries = [] #stockage provisoire

def add_password(site, username, password):
    if not site or not username or not password:
        raise ValueError("Tous les champs sont obligatoires.")
    entries.append({"site": site, "username": username, "password": password})

def import_json(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    for item in data:
        add_password(item.get("site"), item.get("username"), item.get("password"))