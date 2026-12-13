"""Точка входа в desktop-приложение."""
import sys
from PySide6.QtWidgets import QApplication, QMessageBox
from desktop.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    try:
        window = MainWindow()
    except Exception as exc:
        QMessageBox.critical(None, "Ошибка запуска", str(exc))
        return 1
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
