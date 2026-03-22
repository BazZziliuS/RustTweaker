"""Страница твиков — список слева, превью-панель справа с кнопкой копирования."""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QApplication,
)
from PyQt6.QtCore import Qt
from qfluentwidgets import (
    SwitchButton, PushButton, SubtitleLabel, BodyLabel, CaptionLabel,
    ScrollArea, CardWidget, ToolButton, FluentIcon as FIF,
    InfoBar, InfoBarPosition,
)

from ..constants import ACCENT
from ..data.tweaks import TWEAKS, TWEAK_CATEGORIES
from ..core.settings import load_settings, save_settings
from ..core.appliers import apply_tweaks, remove_tweaks
from ..core.image_loader import load_pixmap, is_animated, setup_animated_label
from ._base import format_commands

# Прозрачный фон для Mica
_TRANSPARENT = "background: transparent;"


class TweaksPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.app = parent
        self.setObjectName("tweaksPage")
        self.setStyleSheet(_TRANSPARENT)

        self._switches: dict[str, SwitchButton] = {}
        self._current_params_text = ""

        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ══════ Левая часть — список ══════
        left = ScrollArea()
        left.setWidgetResizable(True)
        left.setStyleSheet(_TRANSPARENT)

        container = QWidget()
        container.setStyleSheet(_TRANSPARENT)
        layout = QVBoxLayout(container)
        layout.setContentsMargins(20, 20, 12, 20)
        layout.setSpacing(4)

        applied = load_settings().get("applied_tweaks", [])

        # Шапка
        top = QHBoxLayout()
        top.addWidget(SubtitleLabel("Твики"))
        top.addStretch()
        reset_btn = PushButton("Сбросить")
        reset_btn.clicked.connect(self._reset_all)
        top.addWidget(reset_btn)
        apply_btn = PushButton("Применить")
        apply_btn.setStyleSheet(f"PushButton {{ background-color: {ACCENT}; color: white; }}")
        apply_btn.clicked.connect(self._apply_all)
        top.addWidget(apply_btn)
        layout.addLayout(top)

        for cat_id, cat_name in TWEAK_CATEGORIES.items():
            cat_label = BodyLabel(cat_name)
            cat_label.setStyleSheet(f"color: {ACCENT}; font-weight: bold; margin-top: 12px; {_TRANSPARENT}")
            layout.addWidget(cat_label)

            for tweak_id, tweak in TWEAKS.items():
                if tweak["category"] != cat_id:
                    continue

                card = CardWidget()
                card.setCursor(Qt.CursorShape.PointingHandCursor)
                hl = QHBoxLayout(card)
                hl.setContentsMargins(12, 8, 12, 8)

                sw = SwitchButton()
                sw.setChecked(tweak_id in applied)
                sw.checkedChanged.connect(lambda c, tid=tweak_id: self._on_toggle(tid, c))
                hl.addWidget(sw)
                self._switches[tweak_id] = sw

                txt = QVBoxLayout()
                txt.setSpacing(0)
                name = BodyLabel(tweak["name"])
                name.setStyleSheet("font-weight: bold;")
                txt.addWidget(name)
                desc = CaptionLabel(tweak["description"])
                desc.setStyleSheet("color: gray;")
                txt.addWidget(desc)
                hl.addLayout(txt, 1)

                card.mousePressEvent = lambda e, tid=tweak_id: self._show_preview(tid)
                layout.addWidget(card)

        layout.addStretch()
        left.setWidget(container)
        root.addWidget(left, 1)

        # ══════ Правая панель — превью ══════
        self._sidebar = QFrame()
        self._sidebar.setFixedWidth(420)
        self._sidebar.setStyleSheet(
            "QFrame { background: transparent; border-left: 1px solid rgba(255,255,255,0.06); }"
        )
        sl = QVBoxLayout(self._sidebar)
        sl.setContentsMargins(16, 20, 16, 20)
        sl.setSpacing(8)

        self._preview_title = SubtitleLabel("")
        sl.addWidget(self._preview_title)

        self._preview_image = QLabel()
        self._preview_image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._preview_image.setMinimumHeight(240)
        self._preview_image.setStyleSheet(
            "background-color: rgba(17,17,34,150); border-radius: 8px; padding: 4px;"
        )
        sl.addWidget(self._preview_image)

        self._preview_desc = BodyLabel("")
        self._preview_desc.setWordWrap(True)
        self._preview_desc.setStyleSheet("color: gray;")
        sl.addWidget(self._preview_desc)

        # Параметры + кнопка копирования
        params_header = QHBoxLayout()
        self._params_label_title = CaptionLabel("")
        self._params_label_title.setStyleSheet(f"color: {ACCENT}; font-weight: bold;")
        params_header.addWidget(self._params_label_title)
        params_header.addStretch()

        self._copy_btn = ToolButton(FIF.COPY)
        self._copy_btn.setFixedSize(28, 28)
        self._copy_btn.setToolTip("Скопировать команды")
        self._copy_btn.clicked.connect(self._copy_params)
        self._copy_btn.hide()
        params_header.addWidget(self._copy_btn)
        sl.addLayout(params_header)

        # Скроллируемый блок команд
        from PyQt6.QtWidgets import QScrollArea
        params_scroll = QScrollArea()
        params_scroll.setWidgetResizable(True)
        params_scroll.setStyleSheet(
            "QScrollArea { background: transparent; border: none; }"
            "QScrollBar:vertical { width: 6px; background: transparent; }"
            f"QScrollBar::handle:vertical {{ background: {ACCENT}; border-radius: 3px; min-height: 20px; }}"
            "QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }"
        )

        self._preview_params = QLabel("")
        self._preview_params.setWordWrap(True)
        self._preview_params.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )
        self._preview_params.setStyleSheet(
            f"color: {ACCENT}; font-family: Consolas; font-size: 12px; background: transparent; padding: 0;"
        )
        self._preview_params.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        params_scroll.setWidget(self._preview_params)

        sl.addWidget(params_scroll, 1)
        self._set_preview_empty()
        root.addWidget(self._sidebar)

    def _stop_animation(self):
        """Останавливает текущую анимацию если есть."""
        movie = getattr(self._preview_image, "_movie_ref", None)
        if movie:
            movie.stop()
            self._preview_image._movie_ref = None

    def _show_no_image(self):
        self._preview_image.clear()
        self._preview_image.setText("Нет изображения")
        self._preview_image.setStyleSheet(
            "background-color: rgba(17,17,34,150); border-radius: 8px; padding: 4px; color: gray; font-size: 13px;"
        )

    def _set_preview_empty(self):
        self._stop_animation()
        self._preview_title.setText("Превью")
        self._preview_image.clear()
        self._preview_image.setText("Нажмите на твик")
        self._preview_image.setStyleSheet(
            "background-color: rgba(17,17,34,150); border-radius: 8px; padding: 4px; color: gray; font-size: 13px;"
        )
        self._preview_desc.setText("")
        self._params_label_title.setText("")
        self._preview_params.setText("")
        self._copy_btn.hide()
        self._current_params_text = ""

    def _show_preview(self, tweak_id):
        tweak = TWEAKS[tweak_id]
        images = tweak.get("images", {})
        is_on = self._switches[tweak_id].isChecked()
        img_file = images.get("on" if is_on else "off") or images.get("on", "")

        self._preview_title.setText(tweak["name"])

        # Картинка — статичная или анимированная
        self._stop_animation()
        if img_file and is_animated(img_file):
            if setup_animated_label(self._preview_image, img_file, max_w=390, max_h=260):
                self._preview_image.setStyleSheet("background: transparent;")
            else:
                self._show_no_image()
        elif img_file:
            px = load_pixmap(img_file, max_w=390, max_h=260)
            if px:
                self._preview_image.setPixmap(px)
                self._preview_image.setText("")
                self._preview_image.setStyleSheet("background: transparent;")
            else:
                self._show_no_image()
        else:
            self._show_no_image()

        self._preview_desc.setText(tweak["description"])

        params = format_commands(tweak["commands"])
        if params:
            self._params_label_title.setText("Параметры:")
            self._preview_params.setText(params)
            self._current_params_text = params
            self._copy_btn.show()
        else:
            self._params_label_title.setText("")
            self._preview_params.setText("")
            self._current_params_text = ""
            self._copy_btn.hide()

    def _copy_params(self):
        if self._current_params_text:
            QApplication.clipboard().setText(self._current_params_text)
            InfoBar.success("Скопировано", "Команды скопированы в буфер обмена",
                            duration=2000, position=InfoBarPosition.TOP_RIGHT,
                            parent=self.window())

    def _on_toggle(self, tweak_id, checked):
        settings = load_settings()
        applied = settings.get("applied_tweaks", [])
        if checked and tweak_id not in applied:
            applied.append(tweak_id)
        elif not checked:
            applied = [t for t in applied if t != tweak_id]
        settings["applied_tweaks"] = applied
        save_settings(settings)
        if self._preview_title.text() == TWEAKS[tweak_id]["name"]:
            self._show_preview(tweak_id)

    def _apply_all(self):
        settings = load_settings()
        rust_path = settings.get("selected_path", "")
        if not rust_path:
            self.app.show_status("Укажите путь к Rust в настройках!", error=True)
            return
        applied = [tid for tid, sw in self._switches.items() if sw.isChecked()]
        settings["applied_tweaks"] = applied
        save_settings(settings)
        apply_tweaks(rust_path, applied)
        self.app.show_status(f"Применено {len(applied)} твиков")

    def _reset_all(self):
        for sw in self._switches.values():
            sw.setChecked(False)
        settings = load_settings()
        rust_path = settings.get("selected_path", "")
        if rust_path:
            remove_tweaks(rust_path, list(TWEAKS.keys()))
        settings["applied_tweaks"] = []
        save_settings(settings)
        self._set_preview_empty()
        self.app.show_status("Все твики сброшены")
