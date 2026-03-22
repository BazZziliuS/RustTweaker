"""Загрузка изображений: статичные (QPixmap) и анимированные webp (QMovie)."""

from __future__ import annotations
from pathlib import Path
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import Qt, QByteArray, QBuffer, QIODevice, QSize
from PyQt6.QtWidgets import QLabel

from ..constants import PROJECT_ROOT, PREVIEW_MAX_WIDTH, PREVIEW_MAX_HEIGHT

IMGS_DIR = PROJECT_ROOT / "imgs"

_pixmap_cache: dict[str, QPixmap] = {}


def is_animated(filename: str) -> bool:
    """Проверяет, анимированный ли webp файл (через Pillow, ленивый импорт)."""
    if not filename.endswith(".webp"):
        return False
    filepath = IMGS_DIR / filename
    if not filepath.exists():
        return False
    try:
        from PIL import Image
        img = Image.open(filepath)
        return getattr(img, "n_frames", 1) > 1
    except Exception:
        return False


def load_pixmap(filename: str, max_w: int = PREVIEW_MAX_WIDTH,
                max_h: int = PREVIEW_MAX_HEIGHT) -> QPixmap | None:
    """Загружает статичное изображение с пропорциональным масштабом."""
    if not filename:
        return None
    cache_key = f"{filename}_{max_w}x{max_h}"
    if cache_key in _pixmap_cache:
        return _pixmap_cache[cache_key]
    filepath = IMGS_DIR / filename
    if not filepath.exists():
        return None
    try:
        px = QPixmap(str(filepath))
        if px.isNull():
            return None
        scaled = px.scaled(max_w, max_h, Qt.AspectRatioMode.KeepAspectRatio,
                           Qt.TransformationMode.SmoothTransformation)
        _pixmap_cache[cache_key] = scaled
        return scaled
    except Exception:
        return None


def setup_animated_label(label: QLabel, filename: str,
                         max_w: int = PREVIEW_MAX_WIDTH,
                         max_h: int = PREVIEW_MAX_HEIGHT) -> bool:
    """Настраивает QLabel для анимированного webp через QMovie.
    Возвращает True если анимация запущена."""
    from PyQt6.QtGui import QMovie

    filepath = IMGS_DIR / filename
    if not filepath.exists():
        return False

    try:
        movie = QMovie(str(filepath))
        if not movie.isValid():
            return False
        movie.setScaledSize(QSize(max_w, max_h))
        # Сохраняем ссылку на movie чтобы не был собран GC
        label._movie_ref = movie
        label.setMovie(movie)
        movie.start()
        return True
    except Exception:
        return False


def clear_cache():
    _pixmap_cache.clear()
