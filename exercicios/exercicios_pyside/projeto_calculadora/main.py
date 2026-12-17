# Projeto Calculadora - PySide6 - Baseado na aula do curso do
# professor Otávio Miranda.
import sys
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (QApplication)
from main_window import MainWindow
from environment import WINDOW_ICON_PATH
from display import Display

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()

    # Display
    display = Display('É um display')
    window.add_to_v_Layout(display)

    # Application icon
    icon = QIcon(str(WINDOW_ICON_PATH))
    window.setWindowIcon(icon)
    app.setWindowIcon(icon)

    window.adjustFixedSize()
    window.show()
    app.exec()
