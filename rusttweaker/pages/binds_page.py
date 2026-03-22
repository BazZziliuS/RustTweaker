"""Страница биндов — сайдбар с превью справа, анимация, копирование."""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QScrollArea, QApplication,
)
from PyQt6.QtCore import Qt
from qfluentwidgets import (
    SwitchButton, PushButton, SubtitleLabel, BodyLabel, CaptionLabel,
    ScrollArea, LineEdit, ToolButton, FluentIcon as FIF,
    CardWidget, InfoBar, InfoBarPosition,
)

from ..constants import ACCENT
from ..data.binds import BIND_TEMPLATES
from ..core.settings import load_settings, save_settings
from ..core.appliers import apply_single_bind
from ..core.image_loader import load_pixmap, is_animated, setup_animated_label
from ._base import format_bind_command

_T = "background: transparent;"


class BindsPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.app = parent
        self.setObjectName("bindsPage")
        self.setStyleSheet(_T)

        self._switches: dict[str, SwitchButton] = {}
        self._key_edits: dict[str, LineEdit] = {}
        self._current_params = ""

        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ══════ Левая часть ══════
        left = ScrollArea()
        left.setWidgetResizable(True)
        left.setStyleSheet(_T)

        container = QWidget()
        container.setStyleSheet(_T)
        layout = QVBoxLayout(container)
        layout.setContentsMargins(20, 20, 12, 20)
        layout.setSpacing(4)

        saved_binds = load_settings().get("binds", {})

        # Шапка
        top = QHBoxLayout()
        top.addWidget(SubtitleLabel("Бинды"))
        top.addStretch()
        reset_btn = PushButton("Сбросить")
        reset_btn.clicked.connect(self._reset_all)
        top.addWidget(reset_btn)
        apply_btn = PushButton("Применить")
        apply_btn.setStyleSheet(f"PushButton {{ background-color: {ACCENT}; color: white; }}")
        apply_btn.clicked.connect(self._apply_all)
        top.addWidget(apply_btn)
        layout.addLayout(top)

        for bid, bind in BIND_TEMPLATES.items():
            card = CardWidget()
            card.setCursor(Qt.CursorShape.PointingHandCursor)
            hl = QHBoxLayout(card)
            hl.setContentsMargins(12, 8, 12, 8)

            sw = SwitchButton()
            sw.setChecked(bid in saved_binds)
            sw.checkedChanged.connect(lambda c, b=bid: self._on_toggle(b, c))
            hl.addWidget(sw)
            self._switches[bid] = sw

            txt = QVBoxLayout()
            txt.setSpacing(0)
            name = BodyLabel(bind["name"])
            name.setStyleSheet("font-weight: bold;")
            txt.addWidget(name)
            desc = CaptionLabel(bind["description"])
            desc.setStyleSheet("color: gray;")
            txt.addWidget(desc)
            hl.addLayout(txt, 1)

            key_edit = LineEdit()
            key_edit.setFixedWidth(70)
            key_edit.setText(saved_binds.get(bid, {}).get("key", bind["default_key"]))
            key_edit.setPlaceholderText("Key")
            hl.addWidget(key_edit)
            self._key_edits[bid] = key_edit

            card.mousePressEvent = lambda e, b=bid: self._show_preview(b)
            layout.addWidget(card)

        layout.addStretch()
        left.setWidget(container)
        root.addWidget(left, 1)

        # ══════ Сайдбар превью ══════
        sidebar = QFrame()
        sidebar.setFixedWidth(420)
        sidebar.setStyleSheet("QFrame { background: transparent; border-left: 1px solid rgba(255,255,255,0.06); }")
        sl = QVBoxLayout(sidebar)
        sl.setContentsMargins(16, 20, 16, 20)
        sl.setSpacing(8)

        self._preview_title = SubtitleLabel("Превью")
        sl.addWidget(self._preview_title)

        self._preview_image = QLabel()
        self._preview_image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._preview_image.setMinimumHeight(240)
        self._preview_image.setText("Нажмите на бинд")
        self._preview_image.setStyleSheet(
            "background-color: rgba(17,17,34,150); border-radius: 8px; padding: 4px; color: gray; font-size: 13px;"
        )
        sl.addWidget(self._preview_image)

        self._preview_desc = BodyLabel("")
        self._preview_desc.setWordWrap(True)
        self._preview_desc.setStyleSheet("color: gray;")
        sl.addWidget(self._preview_desc)

        # Команда + копирование
        ph = QHBoxLayout()
        self._params_title = CaptionLabel("")
        self._params_title.setStyleSheet(f"color: {ACCENT}; font-weight: bold;")
        ph.addWidget(self._params_title)
        ph.addStretch()
        self._copy_btn = ToolButton(FIF.COPY)
        self._copy_btn.setFixedSize(28, 28)
        self._copy_btn.setToolTip("Скопировать команду")
        self._copy_btn.clicked.connect(self._copy_params)
        self._copy_btn.hide()
        ph.addWidget(self._copy_btn)
        sl.addLayout(ph)

        self._preview_params = QLabel("")
        self._preview_params.setWordWrap(True)
        self._preview_params.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self._preview_params.setStyleSheet(f"color: {ACCENT}; font-family: Consolas; font-size: 12px; background: transparent;")
        sl.addWidget(self._preview_params)

        sl.addStretch()
        root.addWidget(sidebar)

    def _stop_animation(self):
        movie = getattr(self._preview_image, "_movie_ref", None)
        if movie:
            movie.stop()
            self._preview_image._movie_ref = None

    def _show_preview(self, bid):
        bind = BIND_TEMPLATES[bid]
        key = self._key_edits[bid].text() or bind["default_key"]
        img_file = bind.get("image", "")

        self._preview_title.setText(bind["name"])
        self._stop_animation()

        if img_file and is_animated(img_file):
            setup_animated_label(self._preview_image, img_file, max_w=390, max_h=260)
            self._preview_image.setStyleSheet("background: transparent;")
        elif img_file:
            px = load_pixmap(img_file, max_w=390, max_h=260)
            if px:
                self._preview_image.setPixmap(px)
                self._preview_image.setText("")
                self._preview_image.setStyleSheet("background: transparent;")
            else:
                self._preview_image.clear()
                self._preview_image.setText("Нет изображения")
        else:
            self._preview_image.clear()
            self._preview_image.setText("Нет изображения")

        self._preview_desc.setText(bind["description"])
        cmd = format_bind_command(bind["command"], key)
        self._preview_params.setText(cmd)
        self._current_params = cmd
        self._params_title.setText("Команда:")
        self._copy_btn.show()

    def _copy_params(self):
        if self._current_params:
            QApplication.clipboard().setText(self._current_params)
            InfoBar.success("Скопировано", "Команда скопирована", duration=2000,
                            position=InfoBarPosition.TOP_RIGHT, parent=self.window())

    def _on_toggle(self, bid, checked):
        settings = load_settings()
        saved = settings.get("binds", {})
        if checked:
            key = self._key_edits[bid].text() or BIND_TEMPLATES[bid]["default_key"]
            saved[bid] = {"key": key, "command": BIND_TEMPLATES[bid]["command"]}
        else:
            saved.pop(bid, None)
        settings["binds"] = saved
        save_settings(settings)

    def _apply_all(self):
        settings = load_settings()
        rust_path = settings.get("selected_path", "")
        if not rust_path:
            self.app.show_status("Укажите путь к Rust в настройках!", error=True)
            return
        saved = {}
        for bid, sw in self._switches.items():
            if sw.isChecked():
                key = self._key_edits[bid].text() or BIND_TEMPLATES[bid]["default_key"]
                cmd = BIND_TEMPLATES[bid]["command"]
                saved[bid] = {"key": key, "command": cmd}
                apply_single_bind(rust_path, key, cmd)
        settings["binds"] = saved
        save_settings(settings)
        self.app.show_status(f"Применено {len(saved)} биндов")

    def _reset_all(self):
        for sw in self._switches.values():
            sw.setChecked(False)
        settings = load_settings()
        settings["binds"] = {}
        save_settings(settings)
        self.app.show_status("Все бинды сброшены")
