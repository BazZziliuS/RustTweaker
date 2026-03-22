"""Страница графики — сайдбар с превью справа, слайдеры, прозрачный фон."""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QScrollArea, QApplication,
)
from PyQt6.QtCore import Qt
from qfluentwidgets import (
    PushButton, SubtitleLabel, BodyLabel, CaptionLabel,
    ScrollArea, Slider, SwitchButton, ToolButton, FluentIcon as FIF,
    CardWidget, InfoBar, InfoBarPosition,
)

from ..constants import ACCENT
from ..data.graphics import GRAPHICS_SETTINGS, GRAPHICS_PRESETS
from ..core.settings import load_settings, save_settings
from ..core.appliers import apply_graphics
from ..core.image_loader import load_pixmap, is_animated, setup_animated_label

_T = "background: transparent;"


class GraphicsPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.app = parent
        self.setObjectName("graphicsPage")
        self.setStyleSheet(_T)

        self._sliders: dict[str, Slider | SwitchButton] = {}
        self._value_labels: dict[str, BodyLabel] = {}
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

        saved = load_settings().get("graphics", {})

        # Шапка
        top = QHBoxLayout()
        top.addWidget(SubtitleLabel("Графика"))
        top.addStretch()
        apply_btn = PushButton("Применить")
        apply_btn.setStyleSheet(f"PushButton {{ background-color: {ACCENT}; color: white; }}")
        apply_btn.clicked.connect(self._apply)
        top.addWidget(apply_btn)
        layout.addLayout(top)

        # Пресеты
        pr = QHBoxLayout()
        for pid, preset in GRAPHICS_PRESETS.items():
            btn = PushButton(preset["label"])
            btn.clicked.connect(lambda c=False, p=pid: self._apply_preset(p))
            pr.addWidget(btn)
        pr.addStretch()
        layout.addLayout(pr)

        # Карточки
        for sid, setting in GRAPHICS_SETTINGS.items():
            options = setting["options"]
            max_val = len(options) - 1
            current = saved.get(sid, 0)
            if isinstance(current, str):
                current = int(current) if current.isdigit() else 0
            current = min(current, max_val)

            card = CardWidget()
            card.setCursor(Qt.CursorShape.PointingHandCursor)
            vl = QVBoxLayout(card)
            vl.setContentsMargins(12, 8, 12, 8)
            vl.setSpacing(4)

            title_row = QHBoxLayout()
            title_row.addWidget(BodyLabel(setting["name"]))
            title_row.addStretch()
            val_label = BodyLabel(options[current])
            val_label.setStyleSheet(f"color: {ACCENT};")
            title_row.addWidget(val_label)
            self._value_labels[sid] = val_label
            vl.addLayout(title_row)

            if sid == "glass_reflection":
                sw = SwitchButton()
                sw.setChecked(current == 0)
                sw.checkedChanged.connect(lambda c, s=sid: self._on_switch(s, c))
                vl.addWidget(sw)
                self._sliders[sid] = sw
            else:
                slider = Slider(Qt.Orientation.Horizontal)
                slider.setRange(0, max_val)
                slider.setValue(current)
                slider.valueChanged.connect(lambda v, s=sid: self._on_slide(s, v))
                vl.addWidget(slider)
                self._sliders[sid] = slider

            card.mousePressEvent = lambda e, s=sid: self._show_preview(s)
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
        self._preview_image.setText("Нажмите на параметр")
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

    def _get_value(self, sid) -> int:
        w = self._sliders[sid]
        return (0 if w.isChecked() else 2) if isinstance(w, SwitchButton) else w.value()

    def _on_slide(self, sid, val):
        self._value_labels[sid].setText(GRAPHICS_SETTINGS[sid]["options"][val])
        if self._preview_title.text() != "Превью":
            self._show_preview(sid)

    def _on_switch(self, sid, checked):
        opts = GRAPHICS_SETTINGS[sid]["options"]
        self._value_labels[sid].setText(opts[0] if checked else opts[1])
        if self._preview_title.text() != "Превью":
            self._show_preview(sid)

    def _show_preview(self, sid):
        setting = GRAPHICS_SETTINGS[sid]
        val = self._get_value(sid)
        img_file = setting.get("images", {}).get(val, "")
        if sid == "glass_reflection":
            opt_text = setting["options"][0 if val == 0 else 1]
        else:
            opt_text = setting["options"][val] if val < len(setting["options"]) else "?"

        self._preview_title.setText(f"{setting['name']}: {opt_text}")

        # Остановить старую анимацию
        movie = getattr(self._preview_image, "_movie_ref", None)
        if movie:
            movie.stop()
            self._preview_image._movie_ref = None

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

        self._preview_desc.setText(f"Управляет качеством {setting['name'].lower()}")
        cmd = f"{setting['command']}  {val}"
        self._preview_params.setText(cmd)
        self._current_params = cmd
        self._params_title.setText("Команда:")
        self._copy_btn.show()

    def _copy_params(self):
        if self._current_params:
            QApplication.clipboard().setText(self._current_params)
            InfoBar.success("Скопировано", "Команда скопирована", duration=2000,
                            position=InfoBarPosition.TOP_RIGHT, parent=self.window())

    def _apply_preset(self, preset_id):
        preset = GRAPHICS_PRESETS[preset_id]
        for sid, val in preset["settings"].items():
            if sid in self._sliders:
                w = self._sliders[sid]
                if isinstance(w, SwitchButton):
                    w.setChecked(val == 0)
                else:
                    w.setValue(val)
        self.app.show_status(f'Пресет "{preset["label"]}" загружен')

    def _apply(self):
        settings = load_settings()
        rust_path = settings.get("selected_path", "")
        if not rust_path:
            self.app.show_status("Укажите путь к Rust в настройках!", error=True)
            return
        selections = {sid: self._get_value(sid) for sid in GRAPHICS_SETTINGS}
        settings["graphics"] = selections
        save_settings(settings)
        apply_graphics(rust_path, selections)
        self.app.show_status("Настройки графики применены")
