# Projeto Calculadora - PySide6 - Baseado na aula do curso do
# professor Otávio Miranda.
import sys
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (QApplication, QLabel)
from main_window import MainWindow
from environment import WINDOW_ICON_PATH

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()

    label_1 = QLabel('Meu texto')
    label_1.setStyleSheet('font-size: 100px;')
    window.add_widget_v_Layout(label_1)
    window.adjustFixedSize()

    # Application icon
    icon = QIcon(str(WINDOW_ICON_PATH))
    window.setWindowIcon(icon)
    app.setWindowIcon(icon)

    window.show()
    app.exec()
