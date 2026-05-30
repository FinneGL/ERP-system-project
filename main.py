import sys
from dataclasses import dataclass

from PyQt5.QtWidgets import (QApplication, QVBoxLayout, QHBoxLayout,
                             QPushButton)

from basewindow import BaseWindow, Drawer
from jobs import JobsWindow
from warehouse import WarehouseWindow
from settings import SettingsWindow

class BusinessERP(BaseWindow):
    def __init__(self) -> None:
        super().__init__("Robocode ERP System")
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)

        self.drawer_layout = QVBoxLayout()
        self.content_layout = QVBoxLayout()

        self.current_content_widget = None

        self.warehouse_window = WarehouseWindow()
        self.jobs_window = JobsWindow()
        self.settings_window = SettingsWindow()

        self.drawer = Drawer()
        self.init_drawer()

        self.drawer_layout.addWidget(self.drawer.widget)

        main_layout.addLayout(self.drawer_layout)
        main_layout.addLayout(self.content_layout)

        self.setLayout(main_layout)

    def init_drawer(self) -> None:
        @dataclass
        class DrawerButton:
            """
                A data class representing a button in the drawer.

                Parameters
                    - widget (QPushButton): The button widget that is displayed in the drawer.
                    - open_icon (str): The icon to be displayed on the button when the drawer is open.
                    - close_icon (str): The icon to be displayed on the button when the drawer is closed.

            """
            widget: QPushButton
            open_icon: str
            close_icon: str

        home_page_button = QPushButton("Home")
        home_page_button.setObjectName("drawer-button")
        # home_page_button.clicked.connect()
        home_page_button_widget = DrawerButton(home_page_button, "Home", "H")

        warehouse_page_button = QPushButton("Warehouse")
        warehouse_page_button.setObjectName("drawer-button")
        warehouse_page_button.clicked.connect(lambda: self.show_window(self.warehouse_window))
        warehouse_page_button_widget = DrawerButton(warehouse_page_button, "Warehouse", "W")

        jobs_page_button = QPushButton("Jobs")
        jobs_page_button.setObjectName("drawer-button")
        jobs_page_button.clicked.connect(lambda: self.show_window(self.jobs_window))
        jobs_page_button_widget = DrawerButton(jobs_page_button, "Jobs", "J")

        settings_page_button = QPushButton("Settings")
        settings_page_button.setObjectName("drawer-button")
        settings_page_button.clicked.connect(lambda: self.show_window(self.settings_window))
        settings_page_button_widget = DrawerButton(settings_page_button, "Settings", "S")

        quit_page_button = QPushButton("Quit")
        quit_page_button.setObjectName("drawer-button")
        # quit_page_button.clicked.connect()
        quit_page_button_widget = DrawerButton(quit_page_button, "Quit", "Q")

        settings_page_button.clicked.connect(lambda: self.show_window(self.settings_window))
        quit_page_button.clicked.connect(self.close)

        self.drawer.init_layout(home_page_button_widget,
                                warehouse_page_button_widget,
                                jobs_page_button_widget,
                                settings_page_button_widget,
                                quit_page_button_widget)

    def show_window(self, widget_window):
        if self.current_content_widget is not None:
            self.content_layout.removeWidget(self.current_content_widget)
            self.current_content_widget.setParent(None)
        self.content_layout.addWidget(widget_window)
        self.current_content_widget = widget_window


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BusinessERP()
    window.show()
    sys.exit(app.exec_())

