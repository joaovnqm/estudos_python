from PySide6.QtWidgets import (QMainWindow, QVBoxLayout, QWidget)


class MainWindow(QMainWindow):
    def __init__(self, parent: QWidget | None = None, *args, **kwargs) -> None:
        super().__init__(parent, *args, **kwargs)

        # Setting up the basic layout.
        self.central_widget = QWidget()
        self.vertical_layout = QVBoxLayout()
        self.central_widget.setLayout(self.vertical_layout)
        self.setCentralWidget(self.central_widget)

        # Setting the window title.
        self.setWindowTitle('Calculadora')

    # Adjusting the window size.
    def adjustFixedSize(self):
        self.adjustSize()
        self.setFixedSize(self.width(), self.height())

    def add_widget_v_Layout(self, widget: QWidget):
        self.vertical_layout.addWidget(widget)
