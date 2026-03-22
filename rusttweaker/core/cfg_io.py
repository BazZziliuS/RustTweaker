"""Чтение и запись cfg-файлов Rust (client.cfg, keys.cfg)."""

import os
import shutil
from datetime import datetime

from .settings import ensure_dirs, BACKUPS_DIR


def read_cfg(rust_path: str, cfg_name: str) -> dict[str, str]:
    """Читает cfg файл в dict {key: value}."""
    cfg_path = os.path.join(rust_path, cfg_name)
    result = {}
    if not os.path.isfile(cfg_path):
        return result
    with open(cfg_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("//"):
                continue
            parts = line.split(" ", 1)
            if len(parts) == 2:
                result[parts[0]] = parts[1].strip('"')
            elif len(parts) == 1:
                result[parts[0]] = ""
    return result


def write_cfg(rust_path: str, cfg_name: str, data: dict[str, str]):
    """Записывает dict в cfg файл."""
    cfg_path = os.path.join(rust_path, cfg_name)
    os.makedirs(os.path.dirname(cfg_path), exist_ok=True)
    with open(cfg_path, "w", encoding="utf-8") as f:
        for key, value in data.items():
            if " " in value or ";" in value:
                f.write(f'{key} "{value}"\n')
            else:
                f.write(f"{key} {value}\n")


def read_binds(rust_path: str) -> dict[str, str]:
    """Читает keys.cfg: bind key 'command' -> {key: command}."""
    from ..constants import KEYS_CFG
    cfg_path = os.path.join(rust_path, KEYS_CFG)
    result = {}
    if not os.path.isfile(cfg_path):
        return result
    with open(cfg_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if line.lower().startswith("bind "):
                rest = line[5:].strip()
                parts = rest.split(" ", 1)
                if len(parts) == 2:
                    result[parts[0]] = parts[1].strip('"')
    return result


def write_binds(rust_path: str, binds: dict[str, str]):
    """Записывает бинды в keys.cfg."""
    from ..constants import KEYS_CFG
    cfg_path = os.path.join(rust_path, KEYS_CFG)
    os.makedirs(os.path.dirname(cfg_path), exist_ok=True)
    with open(cfg_path, "w", encoding="utf-8") as f:
        for key, command in binds.items():
            if " " in command or ";" in command:
                f.write(f'bind {key} "{command}"\n')
            else:
                f.write(f"bind {key} {command}\n")


def backup_cfg(rust_path: str, cfg_name: str):
    """Создаёт бэкап cfg файла."""
    ensure_dirs()
    src = os.path.join(rust_path, cfg_name)
    if not os.path.isfile(src):
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base = os.path.basename(cfg_name).replace(".", "_")
    dst = BACKUPS_DIR / f"{base}_{timestamp}.bak"
    shutil.copy2(src, dst)
