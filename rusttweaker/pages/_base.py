"""Общие компоненты страниц для PyQt6."""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap

from ..constants import ACCENT, CARD_COLOR
from ..core.image_loader import load_pixmap, is_animated, setup_animated_label


class ExpandableCard(QFrame):
    """Карточка с раскрывающимся превью (картинка + описание параметров)."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._expanded = False
        self._detail_widget: QWidget | None = None
        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(0)

    def add_header(self, widget: QWidget):
        self._layout.insertWidget(0, widget)

    def toggle_preview(self, *, image_file: str = "", description: str = "", params: str = ""):
        if self._expanded:
            self.collapse()
        else:
            self.expand(image_file=image_file, description=description, params=params)

    def expand(self, *, image_file: str = "", description: str = "", params: str = ""):
        self.collapse()
        detail = QWidget()
        detail.setStyleSheet(f"background-color: #111125; border-radius: 6px; margin: 4px 10px 8px 10px;")
        dl = QVBoxLayout(detail)
        dl.setContentsMargins(12, 10, 12, 10)
        dl.setSpacing(4)

        if image_file:
            img_label = QLabel()
            img_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            img_label.setStyleSheet("margin: 0; padding: 0; background: transparent;")
            if is_animated(image_file):
                setup_animated_label(img_label, image_file)
                dl.addWidget(img_label)
            else:
                px = load_pixmap(image_file)
                if px:
                    img_label.setPixmap(px)
                    dl.addWidget(img_label)

        if description:
            desc = QLabel(description)
            desc.setWordWrap(True)
            desc.setStyleSheet("color: gray; font-size: 12px; background: transparent; margin-top: 4px;")
            dl.addWidget(desc)

        if params:
            p = QLabel(params)
            p.setWordWrap(True)
            p.setStyleSheet(f"color: {ACCENT}; font-family: Consolas; font-size: 11px; background: transparent; margin-top: 2px;")
            dl.addWidget(p)

        self._detail_widget = detail
        self._layout.addWidget(detail)
        self._expanded = True

    def collapse(self):
        if self._detail_widget:
            self._layout.removeWidget(self._detail_widget)
            self._detail_widget.deleteLater()
            self._detail_widget = None
        self._expanded = False

    @property
    def is_expanded(self) -> bool:
        return self._expanded


def format_commands(commands: dict[str, str]) -> str:
    if not commands:
        return ""
    return "\n".join(f"{k}  {v}" for k, v in commands.items())


def format_bind_command(command: str, key: str) -> str:
    if ";" in command:
        return f'bind {key} "{command}"'
    return f"bind {key} {command}"
