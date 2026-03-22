"""Страница настроек — прозрачный фон, улучшенные карточки."""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFileDialog
from PyQt6.QtCore import Qt
from qfluentwidgets import (
    PushButton, SubtitleLabel, BodyLabel, CaptionLabel, ScrollArea,
    CardWidget, LineEdit, FluentIcon as FIF, ToolButton,
    InfoBar, InfoBarPosition,
)

from ..constants import ACCENT
from ..core.settings import load_settings, save_settings, APP_DATA_DIR, BACKUPS_DIR
from ..core.cfg_io import backup_cfg
from ..core.rust_finder import find_rust_installations, validate_rust_path
from ..core.image_loader import load_pixmap
from ..constants import CLIENT_CFG, KEYS_CFG

_T = "background: transparent;"


class SettingsPage(ScrollArea):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.app = parent
        self.setObjectName("settingsPage")
        self.setWidgetResizable(True)
        self.setStyleSheet(_T)

        settings = load_settings()

        container = QWidget()
        container.setStyleSheet(_T)
        layout = QVBoxLayout(container)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(8)

        layout.addWidget(SubtitleLabel("Настройки"))

        # ── Путь к Rust ──
        path_card = CardWidget()
        pl = QVBoxLayout(path_card)
        pl.setContentsMargins(16, 14, 16, 14)
        pl.setSpacing(8)

        path_header = QHBoxLayout()
        path_header.addWidget(ToolButton(FIF.FOLDER))
        path_title = BodyLabel("Путь к Rust")
        path_title.setStyleSheet("font-weight: bold;")
        path_header.addWidget(path_title)
        path_header.addStretch()
        pl.addLayout(path_header)

        path_row = QHBoxLayout()
        self.path_edit = LineEdit()
        self.path_edit.setPlaceholderText("Путь к папке Rust...")
        if settings.get("selected_path"):
            self.path_edit.setText(settings["selected_path"])
        path_row.addWidget(self.path_edit, 1)
        browse_btn = PushButton("Обзор")
        browse_btn.setFixedWidth(80)
        browse_btn.setStyleSheet(f"PushButton {{ background-color: {ACCENT}; color: white; }}")
        browse_btn.clicked.connect(self._browse)
        path_row.addWidget(browse_btn)
        pl.addLayout(path_row)

        auto_row = QHBoxLayout()
        auto_btn = PushButton(FIF.SEARCH, "Автопоиск")
        auto_btn.clicked.connect(self._auto_find)
        auto_row.addWidget(auto_btn)
        self.path_status = CaptionLabel("")
        self.path_status.setStyleSheet("color: gray;")
        auto_row.addWidget(self.path_status)
        auto_row.addStretch()
        pl.addLayout(auto_row)

        self.paths_layout = QVBoxLayout()
        pl.addLayout(self.paths_layout)
        layout.addWidget(path_card)
        self._refresh_paths()

        # ── Бэкапы ──
        backup_card = CardWidget()
        bl = QVBoxLayout(backup_card)
        bl.setContentsMargins(16, 14, 16, 14)
        bl.setSpacing(8)

        bh = QHBoxLayout()
        bh.addWidget(ToolButton(FIF.SAVE))
        bt = BodyLabel("Бэкапы конфигурации")
        bt.setStyleSheet("font-weight: bold;")
        bh.addWidget(bt)
        bh.addStretch()
        bl.addLayout(bh)

        bl.addWidget(CaptionLabel(f"Сохраняются в: {BACKUPS_DIR}"))

        br = QHBoxLayout()
        btn_c = PushButton(FIF.DOCUMENT, "Бэкап client.cfg")
        btn_c.clicked.connect(lambda: self._backup("client"))
        br.addWidget(btn_c)
        btn_k = PushButton(FIF.GAME, "Бэкап keys.cfg")
        btn_k.clicked.connect(lambda: self._backup("keys"))
        br.addWidget(btn_k)
        br.addStretch()
        bl.addLayout(br)
        layout.addWidget(backup_card)

        # ── О программе ──
        about_card = CardWidget()
        al = QVBoxLayout(about_card)
        al.setContentsMargins(16, 14, 16, 14)
        al.setSpacing(6)

        ah = QHBoxLayout()
        ah.addWidget(ToolButton(FIF.INFO))
        at = BodyLabel("О программе")
        at.setStyleSheet("font-weight: bold;")
        ah.addWidget(at)
        ah.addStretch()
        al.addLayout(ah)

        splash = load_pixmap("splash_v2.png", max_w=340, max_h=110)
        if splash:
            img = QLabel()
            img.setPixmap(splash)
            img.setStyleSheet("margin: 4px 0;")
            al.addWidget(img)

        al.addWidget(BodyLabel("RustTweaker Python Edition"))
        al.addWidget(CaptionLabel("v1.0 — PyQt6 + Fluent Widgets + Mica"))
        al.addWidget(CaptionLabel(f"Данные: {APP_DATA_DIR}"))
        layout.addWidget(about_card)

        layout.addStretch()
        self.setWidget(container)

    def _browse(self):
        path = QFileDialog.getExistingDirectory(self, "Выберите папку Rust")
        if path:
            path = path.replace("/", "\\")
            ok, msg = validate_rust_path(path)
            if ok:
                self.path_edit.setText(path)
                self._save_path(path)
                self.path_status.setText("OK")
                self.path_status.setStyleSheet("color: #4CAF50;")
            else:
                self.path_status.setText(msg)
                self.path_status.setStyleSheet(f"color: {ACCENT};")

    def _auto_find(self):
        found = find_rust_installations()
        if found:
            self.path_edit.setText(found[0])
            settings = load_settings()
            settings["rust_paths"] = found
            settings["selected_path"] = found[0]
            save_settings(settings)
            self.path_status.setText(f"Найдено: {len(found)}")
            self.path_status.setStyleSheet("color: #4CAF50;")
            self._refresh_paths()
        else:
            self.path_status.setText("Не найден")
            self.path_status.setStyleSheet(f"color: {ACCENT};")

    def _save_path(self, path):
        settings = load_settings()
        settings["selected_path"] = path
        if path not in settings.get("rust_paths", []):
            settings.setdefault("rust_paths", []).append(path)
        save_settings(settings)
        self._refresh_paths()

    def _refresh_paths(self):
        while self.paths_layout.count():
            item = self.paths_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        settings = load_settings()
        selected = settings.get("selected_path", "")
        for p in settings.get("rust_paths", []):
            row = QWidget()
            rl = QHBoxLayout(row)
            rl.setContentsMargins(0, 2, 0, 2)
            is_sel = p == selected
            marker = "●" if is_sel else "○"
            btn = PushButton(f" {marker}  {p}")
            btn.setStyleSheet(f"color: {ACCENT if is_sel else 'gray'}; text-align: left;")
            btn.clicked.connect(lambda c=False, pp=p: self._select(pp))
            rl.addWidget(btn, 1)

            del_btn = ToolButton(FIF.DELETE)
            del_btn.setFixedSize(28, 28)
            del_btn.clicked.connect(lambda c=False, pp=p: self._remove(pp))
            rl.addWidget(del_btn)
            self.paths_layout.addWidget(row)

    def _select(self, path):
        settings = load_settings()
        settings["selected_path"] = path
        save_settings(settings)
        self.path_edit.setText(path)
        self._refresh_paths()
        self.app.show_status(f"Путь: {path}")

    def _remove(self, path):
        settings = load_settings()
        settings["rust_paths"] = [p for p in settings.get("rust_paths", []) if p != path]
        if settings.get("selected_path") == path:
            settings["selected_path"] = settings["rust_paths"][0] if settings["rust_paths"] else ""
        save_settings(settings)
        self._refresh_paths()

    def _backup(self, which):
        settings = load_settings()
        rust_path = settings.get("selected_path", "")
        if not rust_path:
            self.app.show_status("Путь к Rust не указан!", error=True)
            return
        cfg = CLIENT_CFG if which == "client" else KEYS_CFG
        backup_cfg(rust_path, cfg)
        self.app.show_status(f"Бэкап {cfg} создан")
