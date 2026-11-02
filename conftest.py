import sys

import pytest

sys.path.insert(0, "src")

import src.model.storage  # noqa: E402
from model import storage  # noqa: E402


@pytest.fixture(autouse=True)
def fake_data_directory(tmp_path, monkeypatch):
    # Les tests utilisent un dossier temporaire pour ne pas écraser le vrai coffre.
    # Le module est chargé sous deux noms (model et src.model), on redirige les deux.
    for module in (storage, src.model.storage):
        monkeypatch.setattr(module, "PASSWORD_PATH", tmp_path / "password")
        monkeypatch.setattr(module, "STORAGE_PATH", tmp_path / "storage")
