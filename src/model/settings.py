import json
from pathlib import Path

DATA_DIRECTORY = Path("./data")
SETTINGS_PATH = DATA_DIRECTORY / "settings.json"

DEFAULT_AUTO_LOCK_ENABLED = True
DEFAULT_AUTO_LOCK_MINUTES = 5
MIN_AUTO_LOCK_MINUTES = 1
MAX_AUTO_LOCK_MINUTES = 240


def load_auto_lock() -> tuple[bool, int]:
    """Renvoie (activé, délai en minutes) pour le verrouillage automatique."""
    try:
        data = json.loads(SETTINGS_PATH.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return DEFAULT_AUTO_LOCK_ENABLED, DEFAULT_AUTO_LOCK_MINUTES

    enabled = bool(data.get("auto_lock_enabled", DEFAULT_AUTO_LOCK_ENABLED))

    try:
        minutes = int(data.get("auto_lock_minutes", DEFAULT_AUTO_LOCK_MINUTES))
    except (TypeError, ValueError):
        minutes = DEFAULT_AUTO_LOCK_MINUTES

    minutes = max(MIN_AUTO_LOCK_MINUTES, min(MAX_AUTO_LOCK_MINUTES, minutes))
    return enabled, minutes


def save_auto_lock(enabled: bool, minutes: int) -> None:
    """Enregistre les paramètres de verrouillage automatique."""
    minutes = max(MIN_AUTO_LOCK_MINUTES, min(MAX_AUTO_LOCK_MINUTES, int(minutes)))

    try:
        data = json.loads(SETTINGS_PATH.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    data["auto_lock_enabled"] = bool(enabled)
    data["auto_lock_minutes"] = minutes

    DATA_DIRECTORY.mkdir(parents=True, exist_ok=True)
    SETTINGS_PATH.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
