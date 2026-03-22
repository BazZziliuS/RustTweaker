"""Поиск и валидация установок Rust."""

import os
import winreg


def find_rust_installations() -> list[str]:
    """Поиск папок Rust через Steam и стандартные пути."""
    found = []

    # Через реестр Steam
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam")
        steam_path, _ = winreg.QueryValueEx(key, "InstallPath")
        winreg.CloseKey(key)
        rust_steam = os.path.join(steam_path, "steamapps", "common", "Rust")
        if os.path.isdir(rust_steam):
            found.append(rust_steam)

        # Дополнительные библиотеки Steam
        vdf_path = os.path.join(steam_path, "steamapps", "libraryfolders.vdf")
        if os.path.isfile(vdf_path):
            with open(vdf_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip().strip('"')
                    if "path" in line.lower():
                        continue
                    if os.path.isdir(line):
                        p = os.path.join(line, "steamapps", "common", "Rust")
                        if os.path.isdir(p) and p not in found:
                            found.append(p)
    except (FileNotFoundError, OSError):
        pass

    # Стандартные пути
    for drive in "CDEFGH":
        for suffix in [
            f"{drive}:\\Program Files (x86)\\Steam\\steamapps\\common\\Rust",
            f"{drive}:\\SteamLibrary\\steamapps\\common\\Rust",
            f"{drive}:\\Steam\\steamapps\\common\\Rust",
            f"{drive}:\\Games\\Steam\\steamapps\\common\\Rust",
        ]:
            if os.path.isdir(suffix) and suffix not in found:
                found.append(suffix)

    return found


def validate_rust_path(path: str) -> tuple[bool, str]:
    """Проверка папки Rust. Возвращает (ok, error_message)."""
    if not os.path.isdir(path):
        return False, "Папка не найдена"
    if not os.path.isfile(os.path.join(path, "Rust.exe")):
        return False, "Rust.exe не найден"
    cfg_dir = os.path.join(path, "cfg")
    if not os.path.isdir(cfg_dir):
        os.makedirs(cfg_dir, exist_ok=True)
    return True, "OK"
