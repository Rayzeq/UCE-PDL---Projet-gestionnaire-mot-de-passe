import json

from model import storage

MIN_MASTER_PASSWORD_LENGTH = 4


def create_master_password(password: str, confirmation: str):
    if storage.has_password():
        raise ValueError("Un mot de passe principal existe déjà.")

    _check_new_master_password(password, confirmation)
    storage.set_password(password)


def _check_new_master_password(password: str, confirmation: str):
    if len(password) < MIN_MASTER_PASSWORD_LENGTH:
        raise ValueError(
            f"Le mot de passe doit contenir au moins {MIN_MASTER_PASSWORD_LENGTH} caractères."
        )
    if password != confirmation:
        raise ValueError("Les mots de passe ne correspondent pas.")


def change_master_password(old_password: str, new_password: str, confirmation: str):
    if not storage.check_password(old_password):
        raise ValueError("L'ancien mot de passe est incorrect.")

    _check_new_master_password(new_password, confirmation)

    # set_password efface le coffre : on récupère les entrées avant de changer
    entries = storage.load(old_password)
    storage.set_password(new_password)
    storage.save(entries, new_password)


def add_password(
    master_password: str,
    name: str,
    site: str,
    username: str,
    password: str,
):
    if not site or not username or not password:
        raise ValueError("Tous les champs sont obligatoires.")

    entries = storage.load(master_password)

    new_entry = {"name": name, "site": site, "username": username, "password": password}
    if new_entry not in entries:
        entries.append(new_entry)
        storage.save(entries, master_password)


def edit_password(
    master_password: str,
    old_entry: storage.PasswordEntry,
    name: str,
    site: str,
    username: str,
    password: str,
):
    if not site or not username or not password:
        raise ValueError("Tous les champs sont obligatoires.")

    entries = storage.load(master_password)

    # On remplace l'ancienne entrée à la même place
    index = entries.index(old_entry)
    entries[index] = {"name": name, "site": site, "username": username, "password": password}
    storage.save(entries, master_password)


def delete_password(master_password: str, entry: storage.PasswordEntry):
    entries = storage.load(master_password)

    try:
        entries.remove(entry)
    except ValueError:
        return

    storage.save(entries, master_password)


def import_json(master_password: str, file_path):
    with open(file_path, encoding="utf-8") as f:
        data = json.load(f)
    for item in data:
        add_password(
            master_password,
            item.get("name"),
            item.get("site"),
            item.get("username"),
            item.get("password"),
        )
