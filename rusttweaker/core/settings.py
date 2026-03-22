"""Настройки приложения — загрузка/сохранение JSON."""

import json
import os
from pathlib import Path

APP_DATA_DIR = Path(os.environ.get("APPDATA", "")) / "RustTweakerPython"
SETTINGS_FILE = APP_DATA_DIR / "settings.json"
BACKUPS_DIR = APP_DATA_DIR / "backups"

_DEFAULT_SETTINGS = {
    "rust_paths": [],
    "selected_path": "",
    "applied_tweaks": [],
    "graphics": {},
    "binds": {},
}


def ensure_dirs():
    APP_DATA_DIR.mkdir(parents=True, exist_ok=True)
    BACKUPS_DIR.mkdir(parents=True, exist_ok=True)


def load_settings() -> dict:
    ensure_dirs()
    if SETTINGS_FILE.exists():
        with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return dict(_DEFAULT_SETTINGS)


def save_settings(settings: dict):
    ensure_dirs()
    with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2, ensure_ascii=False)
