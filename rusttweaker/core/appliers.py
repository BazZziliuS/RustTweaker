"""Применение твиков, графики и биндов в cfg-файлы Rust."""

from ..constants import CLIENT_CFG, KEYS_CFG
from ..data.tweaks import TWEAKS
from ..data.graphics import GRAPHICS_SETTINGS
from .cfg_io import read_cfg, write_cfg, read_binds, write_binds, backup_cfg


def apply_tweaks(rust_path: str, tweak_ids: list[str]):
    """Применяет выбранные твики в client.cfg."""
    backup_cfg(rust_path, CLIENT_CFG)
    cfg = read_cfg(rust_path, CLIENT_CFG)
    for tid in tweak_ids:
        if tid in TWEAKS:
            cfg.update(TWEAKS[tid]["commands"])
    write_cfg(rust_path, CLIENT_CFG, cfg)


def remove_tweaks(rust_path: str, tweak_ids: list[str]):
    """Удаляет твики из client.cfg."""
    cfg = read_cfg(rust_path, CLIENT_CFG)
    for tid in tweak_ids:
        if tid in TWEAKS:
            for key in TWEAKS[tid]["commands"]:
                cfg.pop(key, None)
    write_cfg(rust_path, CLIENT_CFG, cfg)


def apply_graphics(rust_path: str, selections: dict[str, int]):
    """Применяет графические настройки в client.cfg. Значения — числовые индексы."""
    backup_cfg(rust_path, CLIENT_CFG)
    cfg = read_cfg(rust_path, CLIENT_CFG)
    for setting_id, value in selections.items():
        if setting_id in GRAPHICS_SETTINGS:
            gs = GRAPHICS_SETTINGS[setting_id]
            cfg[gs["command"]] = str(value)
    write_cfg(rust_path, CLIENT_CFG, cfg)


def apply_single_bind(rust_path: str, key: str, command: str):
    """Добавляет или обновляет один бинд."""
    backup_cfg(rust_path, KEYS_CFG)
    binds = read_binds(rust_path)
    binds[key] = command
    write_binds(rust_path, binds)


def remove_single_bind(rust_path: str, key: str):
    """Удаляет один бинд."""
    binds = read_binds(rust_path)
    binds.pop(key, None)
    write_binds(rust_path, binds)
