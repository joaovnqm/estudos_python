# Exercício 1 - PySide6 Usando o deque da biblioteca collections - Baseado na aula do curso do
# professor Otávio Miranda.
from PySide6.QtCore import Slot
from PySide6.QtWidgets import (QApplication, QPushButton, QWidget, QVBoxLayout, QGridLayout,
                               QMainWindow)
import PySide6.QtCore
import sys


class MyWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.central_widget = QWidget()

        self.setCentralWidget(self.central_widget)
        self.setWindowTitle('Minha janela')

        self.botao_1 = QPushButton('Texto do botão')
        self.botao_1.setStyleSheet('font-size: 40px; color: red;')

        self.botao_2 = QPushButton('Texto do botão')
        self.botao_2.setStyleSheet('font-size: 40px; color: green;')

        self.botao_3 = QPushButton('Texto do botão')
        self.botao_3.setStyleSheet('font-size: 40px; color: yellow;')

        # Creating two layouts and nesting one inside the other.
        self.layout_1 = QGridLayout()
        self.layout_2 = QVBoxLayout()
        self.central_widget.setLayout(self.layout_1)

        self.layout_1.addWidget(self.botao_1, 1, 1)
        self.layout_1.addWidget(self.botao_2, 1, 2)
        self.layout_1.addLayout(self.layout_2, 2, 1, 1, 2)
        self.layout_2.addWidget(self.botao_3)

        # Creating the status bar.
        self.status_bar = self.statusBar()
        self.status_bar.showMessage('Exibir mensagem na barra.')

        # Creating the menu bar.
        self.menu = self.menuBar()
        self.first_menu = self.menu.addMenu('Primeiro menu')
        self.first_action = self.first_menu.addAction('Primeira ação')
        self.first_action.triggered.connect(self.slot_example)   # type: ignore

        self.second_action = self.first_menu.addAction('Segunda ação')
        self.second_action.setCheckable(True)
        self.second_action.toggled.connect(self.another_slot)  # type: ignore
        self.second_action.hovered.connect(self.another_slot)

    # Creating slots.
    @Slot()
    def slot_example(self):
        self.status_bar.showMessage('O slot está sendo executado.')

    @Slot()
    def another_slot(self):
        print('Está marcado?', self.second_action.isChecked())


# Verifying the version of the PySide.
print(PySide6.__version__)
print(PySide6.QtCore.__version__)  # type: ignore

# Using QApplication.
if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    app.exec()  # This is the loop of the application.
