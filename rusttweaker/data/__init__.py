"""Данные: твики, графика, бинды, инструменты."""

from .tweaks import TWEAKS, TWEAK_CATEGORIES
from .graphics import GRAPHICS_SETTINGS, GRAPHICS_PRESETS
from .binds import BIND_TEMPLATES
from .instruments import INSTRUMENTS

__all__ = [
    "TWEAKS", "TWEAK_CATEGORIES",
    "GRAPHICS_SETTINGS", "GRAPHICS_PRESETS",
    "BIND_TEMPLATES",
    "INSTRUMENTS",
]
