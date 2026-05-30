from PyQt5.QtWidgets import QVBoxLayout, QLabel

from basewindow import BaseWindow


class WarehouseWindow(BaseWindow):
    def __init__(self):
        super().__init__("WarehouseWindow")
        layout = QVBoxLayout()
        self.setMinimumSize(0, 0)

        layout.addWidget(QLabel("Warehouse"))

        self.setLayout(layout)
