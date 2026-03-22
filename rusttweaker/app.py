"""Главное окно — PyQt6 + Fluent Widgets с Mica-эффектом."""

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from qfluentwidgets import (
    FluentWindow, NavigationItemPosition, setTheme, Theme, setThemeColor,
    FluentIcon as FIF, InfoBar, InfoBarPosition,
)
from PyQt6.QtGui import QColor

from .constants import WINDOW_WIDTH, WINDOW_HEIGHT, ACCENT


class App(FluentWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("RustTweaker Python")
        self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.setMinimumSize(900, 550)

        setTheme(Theme.DARK)
        setThemeColor(QColor(ACCENT))

        # Прозрачный фон Mica (Win11)
        self.setMicaEffectEnabled(True)

        # Ленивый импорт страниц
        from .pages import TweaksPage, GraphicsPage, BindsPage, InstrumentsPage, SettingsPage

        self._tweaks = TweaksPage(self)
        self._graphics = GraphicsPage(self)
        self._binds = BindsPage(self)
        self._instruments = InstrumentsPage(self)
        self._settings = SettingsPage(self)

        self.addSubInterface(self._tweaks, FIF.SPEED_HIGH, "Твики")
        self.addSubInterface(self._graphics, FIF.PALETTE, "Графика")
        self.addSubInterface(self._binds, FIF.GAME, "Бинды")
        self.addSubInterface(self._instruments, FIF.LINK, "Инструменты")
        self.addSubInterface(self._settings, FIF.SETTING, "Настройки",
                             position=NavigationItemPosition.BOTTOM)

    def show_status(self, text: str, error: bool = False):
        if error:
            InfoBar.error("Ошибка", text, duration=3000,
                          position=InfoBarPosition.BOTTOM_RIGHT, parent=self)
        else:
            InfoBar.success("Готово", text, duration=3000,
                            position=InfoBarPosition.BOTTOM_RIGHT, parent=self)
