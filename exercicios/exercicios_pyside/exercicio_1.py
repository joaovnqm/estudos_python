# Exercício 1 - PySide6 Usando o deque da biblioteca collections - Baseado na aula do curso do
# professor Otávio Miranda.
from PySide6.QtWidgets import (QApplication, QPushButton, QWidget, QVBoxLayout, QGridLayout,
                               QMainWindow)
import PySide6.QtCore
import sys


# Verifying the version of the PySide.
print(PySide6.__version__)
print(PySide6.QtCore.__version__)  # type: ignore

# Using QApplication.
app = QApplication(sys.argv)
window = QMainWindow()
central_widget = QWidget()
window.setCentralWidget(central_widget)
window.setWindowTitle('Minha janela')

botao_1 = QPushButton('Texto do botão')
botao_1.setStyleSheet('font-size: 40px; color: red;')

botao_2 = QPushButton('Texto do botão')
botao_2.setStyleSheet('font-size: 40px; color: green;')

botao_3 = QPushButton('Texto do botão')
botao_3.setStyleSheet('font-size: 40px; color: yellow;')

# Creating two layouts and nesting one inside the other.
layout_1 = QGridLayout()
layout_2 = QVBoxLayout()
central_widget.setLayout(layout_1)

layout_1.addWidget(botao_1, 1, 1)
layout_1.addWidget(botao_2, 1, 2)
layout_1.addLayout(layout_2, 2, 1, 1, 2)
layout_2.addWidget(botao_3)


# Creating slots.
def slot_example(status_bar):
    status_bar.showMessage('O slot está sendo executado.')


def another_slot(checked):
    print('Está marcado?', checked)


# Creating the status bar.
status_bar = window.statusBar()
status_bar.showMessage('Exibir mensagem na barra.')

# Creating the menu bar.
menu = window.menuBar()
first_menu = menu.addMenu('Primeiro menu')
first_action = first_menu.addAction('Primeira ação')
first_action.triggered.connect(  # type: ignore
    lambda: slot_example(status_bar)
)

second_action = first_menu.addAction('Segunda ação')
second_action.setCheckable(True)
second_action.triggered.connect(another_slot)  # type: ignore


window.show()
app.exec()  # This is the loop of the application.
