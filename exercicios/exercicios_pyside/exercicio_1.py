# Exercício 1 - PySide6 Usando o deque da biblioteca collections - Baseado na aula do curso do
# professor Otávio Miranda.
from PySide6.QtWidgets import QApplication, QPushButton, QWidget, QVBoxLayout, QGridLayout
import PySide6.QtCore


# Verifying the version of the PySide.
print(PySide6.__version__)
print(PySide6.QtCore.__version__)  # type: ignore

# Using QApplication.
app = QApplication()

botao_1 = QPushButton('Texto do botão')
botao_1.setStyleSheet('font-size: 40px; color: red;')

botao_2 = QPushButton('Texto do botão')
botao_2.setStyleSheet('font-size: 40px; color: green;')

botao_3 = QPushButton('Texto do botão')
botao_3.setStyleSheet('font-size: 40px; color: yellow;')

central_widget = QWidget()

# Creating two layouts and nesting one inside the other.
layout_1 = QGridLayout()
layout_2 = QVBoxLayout()
central_widget.setLayout(layout_1)

layout_1.addWidget(botao_1, 1, 1)
layout_1.addWidget(botao_2, 1, 2)
layout_1.addLayout(layout_2, 2, 1, 1, 2)
layout_2.addWidget(botao_3)

central_widget.show()
app.exec()  # This is the loop of the application.
