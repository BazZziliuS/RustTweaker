"""RustTweaker Python Edition — точка входа (PyQt6)."""

import sys
from PyQt6.QtWidgets import QApplication
from rusttweaker import App

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = App()
    window.show()
    sys.exit(app.exec())
