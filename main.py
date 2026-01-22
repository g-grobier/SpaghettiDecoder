import sys
from PyQt6.QtWidgets import QApplication

from ui.main_window import CodeEditor


# =========================
#  App Entry Point
# =========================
def main():
    app = QApplication(sys.argv)
    window = CodeEditor()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
