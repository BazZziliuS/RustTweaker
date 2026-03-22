"""Глобальные константы приложения."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# UI цвета
BG_COLOR = "#0f0f1a"
SIDEBAR_COLOR = "#12122a"
CARD_COLOR = "#1a1a2e"
ACCENT = "#E54D2E"
ACCENT_HOVER = "#c4381f"
MUTED = "#333"
MUTED_HOVER = "#555"

# Пути конфигов Rust
CLIENT_CFG = "cfg/client.cfg"
KEYS_CFG = "cfg/keys.cfg"

# Окно
WINDOW_WIDTH = 1050
WINDOW_HEIGHT = 680
SIDEBAR_WIDTH = 200

# Превью
PREVIEW_MAX_WIDTH = 520
PREVIEW_MAX_HEIGHT = 300
