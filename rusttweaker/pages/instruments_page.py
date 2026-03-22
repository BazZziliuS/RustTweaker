"""Страница инструментов — карточки с иконками, прозрачный фон."""

import webbrowser
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt
from qfluentwidgets import (
    PushButton, SubtitleLabel, BodyLabel, CaptionLabel, ScrollArea,
    CardWidget, FluentIcon as FIF, ToolButton,
)

from ..constants import ACCENT
from ..data.instruments import INSTRUMENTS

_T = "background: transparent;"

# Маппинг иконок к инструментам
_ICONS = {
    "blog": FIF.DOCUMENT, "wiki": FIF.EDUCATION, "map": FIF.GLOBE,
    "raid_calc": FIF.LABEL, "community_wiki": FIF.PEOPLE,
    "inventory_value": FIF.SHOPPING_CART, "crossbreeding": FIF.LEAF,
    "electrical": FIF.DEVELOPER_TOOLS, "server_stats": FIF.IOT,
    "base_designs": FIF.TILES,
}


class InstrumentsPage(ScrollArea):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("instrumentsPage")
        self.setWidgetResizable(True)
        self.setStyleSheet(_T)

        container = QWidget()
        container.setStyleSheet(_T)
        layout = QVBoxLayout(container)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(6)

        layout.addWidget(SubtitleLabel("Инструменты"))
        layout.addWidget(CaptionLabel("Полезные внешние ресурсы для Rust"))

        for inst in INSTRUMENTS:
            card = CardWidget()
            card.setCursor(Qt.CursorShape.PointingHandCursor)
            hl = QHBoxLayout(card)
            hl.setContentsMargins(14, 12, 14, 12)

            icon = _ICONS.get(inst["id"], FIF.LINK)
            icon_btn = ToolButton(icon)
            icon_btn.setFixedSize(36, 36)
            icon_btn.setEnabled(False)
            hl.addWidget(icon_btn)

            txt = QVBoxLayout()
            txt.setSpacing(2)
            name = BodyLabel(inst["name"])
            name.setStyleSheet("font-weight: bold;")
            txt.addWidget(name)
            desc = CaptionLabel(inst["description"])
            desc.setStyleSheet("color: gray;")
            txt.addWidget(desc)

            url_label = CaptionLabel(inst["url"])
            url_label.setStyleSheet(f"color: {ACCENT}; font-size: 11px;")
            txt.addWidget(url_label)

            hl.addLayout(txt, 1)

            btn = PushButton("Открыть")
            btn.setFixedWidth(90)
            btn.setStyleSheet(f"PushButton {{ background-color: {ACCENT}; color: white; }}")
            btn.clicked.connect(lambda c=False, url=inst["url"]: webbrowser.open(url))
            hl.addWidget(btn)

            layout.addWidget(card)

        layout.addStretch()
        self.setWidget(container)
