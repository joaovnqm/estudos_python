# Projeto Calculadora - PySide6 - Baseado na aula do curso do
# professor Otávio Miranda.
import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QWidget,
                               QLabel)
from main_window import MainWindow

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()

    label_1 = QLabel('Meu texto')
    label_1.setStyleSheet('font-size: 100px;')
    window.vertical_layout.addWidget(label_1)
    window.adjustFixedSize()

    window.show()
    app.exec()
