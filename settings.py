import random

from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QVBoxLayout, QHBoxLayout, QApplication, QTableWidget, QTableWidgetItem, QHeaderView, QLineEdit, QCheckBox, QPushButton
from PyQt5.QtCore import QSettings
from basewindow import BaseWindow
from database import JobsTable


class SettingsWindow(BaseWindow):
    def __init__(self):
        super().__init__("SettingsWindow")

        self.settings = QSettings("ERPSystem")

        layout = QVBoxLayout()
        self.setMinimumSize(0, 0)
        self.table = None
        self.header_layout = QHBoxLayout()
        self.content_layout = QVBoxLayout()
        self.header = QHBoxLayout()
        self.main = QVBoxLayout()
        self.footer = QHBoxLayout()


        self.init_header()
        self.init_main()
        self.init_footer()

        layout.addLayout(self.header)
        layout.addLayout(self.main)
        layout.addLayout(self.footer)

        self.setLayout(layout)

        self.load_settings()

    def set_external_db(self):
        self.checkbox_external_db.setEnabled(False)
        self.checkbox_external_db.setChecked(True)
        self.checkbox_internal_db.setEnabled(True)
        self.checkbox_internal_db.setChecked(False)
        
        for i in range(self.main.count()):
            self.main.itemAt(i).widget().setEnabled(True)

    def set_internal_db(self):        
        self.checkbox_internal_db.setEnabled(False)
        self.checkbox_internal_db.setChecked(True)
        self.checkbox_external_db.setEnabled(True)
        self.checkbox_external_db.setChecked(False)
        
        for i in range(self.main.count()):
            self.main.itemAt(i).widget().setEnabled(True)

    def save_settings(self):
        self.settings.setValue("internal_db", self.checkbox_internal_db.isChecked())
        self.settings.setValue("external_db", self.checkbox_internal_db.isChecked())       
        for i in range(self.main.count()):
            widget = self.main.itemAt(i).widget()
            field_name = widget.placeholderText()
            field_name = field_name.replace(" ", "").lower()
            if widget.text():
                if 'port' in field_name:
                    self.settings.setValue(field_name, str(widget.text()))
                else:
                    self.settings.setValue(field_name, widget.text())     
    def load_settings(self):
        self.checkbox_internal_db.setChecked(
        self.settings.value("internal_db", True, type=bool)
    )

        self.checkbox_external_db.setChecked(
        self.settings.value("external_db", False, type=bool)
    )

        self.host_input.setText(self.settings.value("hostaddress", ""))
        self.port_input.setText(self.settings.value("port", ""))
        self.user_input.setText(self.settings.value("databaseusername", ""))
        self.password_input.setText(self.settings.value("databasepassword", ""))
        self.db_name_input.setText(self.settings.value("databasename", ""))
        
    def init_main(self):
        self.host_input = QLineEdit()
        self.host_input.setPlaceholderText('Host address')

        self.port_input = QLineEdit()
        self.port_input.setPlaceholderText('Port')

        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText('Database username')

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText('Database password')

        self.db_name_input = QLineEdit()
        self.db_name_input.setPlaceholderText('Database name')

        self.main.addWidget(self.host_input)
        self.main.addWidget(self.port_input)
        self.main.addWidget(self.user_input)
        self.main.addWidget(self.password_input)
        self.main.addWidget(self.db_name_input)

    def init_header(self):
        self.checkbox_external_db = QCheckBox("External database")
        self.checkbox_internal_db = QCheckBox("Internal database")

        self.checkbox_external_db.clicked.connect(self.set_external_db)
        self.checkbox_internal_db.clicked.connect(self.set_internal_db)

        self.checkbox_internal_db.setChecked(True)
        self.checkbox_internal_db.setEnabled(False)

        self.checkbox_external_db.setChecked(False)
        self.checkbox_external_db.setEnabled(True)

        self.header.addWidget(self.checkbox_internal_db)
        self.header.addWidget(self.checkbox_external_db)




    def init_footer(self):
        self.save_settings_button = QPushButton('Save settings')
        self.save_settings_button.clicked.connect(self.save_settings)

        self.footer.addWidget(self.save_settings_button)

























# from PyQt5.QtWidgets import *
    


# from basewindow import BaseWindow


# class SettingsWindow(BaseWindow):
#     def __init__(self):
#         super().__init__("Settings")

#         layout = QVBoxLayout()
#         self.header = QVBoxLayout()
#         self.main = QVBoxLayout()
#         self.footer = QVBoxLayout()


#         self.init_header()
#         self.init_main()
#         self.init_footer()

#         layout.addLayout(self.header)
#         layout.addLayout(self.main)
#         layout.addLayout(self.footer)

#     def set_external_db(self):
#         self.checkbox_extrenal_db.setEnabled(False)
#         self.checkbox_extrenal_db.setChecked(True)
#         self.checkbox_internal_db.setChecked(True)
#         self.checkbox_extrenal_db.setEnabled(False)

#         for i in range(self.main.count()) :
#             widget = self.main.itemAt(i).widget()
#             field_name = widget. placeholderText()
#             field_name = field_name.replace(" ", "").lower()
#             if widget.text():
#                 if 'port' in field_name:
#                     self.settings.setValue(field_name, str(widget.text()))
#                 else:
#                     self.settings.setValue(field_name, widget.text())
        

#     def set_internal_db(self):
#         self.checkbox_extrenal_db.setEnabled(False)
#         self.checkbox_extrenal_db.setChecked(True)
#         self.checkbox_internal_db.setChecked(True)
#         self.checkbox_extrenal_db.setEnabled(False)

#         for i in range(self.main.count()):
#             self.main.itemAt(i).widget().setEnabled(True)

#     def save_settings(self):
#         self.settings.setValue("internal_db", self.checkbox_internal_db.isChecked)
#         self.settings.setValue("external_db", self.checkbox_internal_db.isChecked)       
#         for i in range(self.main.count()):
#             widget = self.main.itemAt(i).widget()
#             field_name = widget.placeholderText()
#             field_name = field_name.replace(" ", "").lower()
#             if widget.text():
#                 if 'port' in field_name:
#                     self.settings.setValue(field_name, str(widget.text()))
#                 else:
#                     self.settings.setValue(field_name, widget.text())    
        

#     def init_main(self):
#         self.host_input = QLineEdit()
#         self.host_input.setPlaceholderText('Host adress')

#         self.port_input = QLineEdit()
#         self.port_input.setPlaceholderText('Port')

#         self.user_input = QLineEdit()
#         self.user_input.setPlaceholderText('database username')

#         self.password_input = QLineEdit()
#         self.password_input.setPlaceholderText('Database password')

#         self.db_name_input = QLineEdit()
#         self.db_name_input.setPlaceholderText('Database name')

#         self.main.addWidget(self.host_input)
#         self.main.addWidget(self.port_input)
#         self.main.addWidget(self.user_input)
#         self.main.addWidget(self.password_input)
#         self.main.addWidget(self.db_name_input)
        
#     def init_header(self):
#         self.checkbox_external_db = QCheckBox('External database')
#         self.checkbox_internal_db = QCheckBox('Internal database')

#         self.checkbox_external_db.clicked.connect(self.set_external_db)
#         self.checkbox_internal_db.clicked.connect(self.set_internal_db)

#         self.checkbox_internal_db.setChecked(True)
#         self.checkbox_internal_db.setEnabled(False)

#         self.checkbox_external_db.setChecked(False)
#         self.checkbox_external_db.setEnabled(True)

#         self.header.addWidget(self.checkbox_internal_db)
#         self.header.addWidget(self.checkbox_external_db)

#     def init_footer(self):
#         self.save_settings_button = QPushButton('Save settings')
#         self.save_settings_button.clicked.connect(self.save_settings)

#         self.footer.addWidget(self.save_settings_button)













        


        

       



    