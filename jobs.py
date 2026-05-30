import random

from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView

from basewindow import BaseWindow
from database import JobsTable


class JobsWindow(BaseWindow):
    def __init__(self):
        super().__init__("JobsWindow")
        layout = QVBoxLayout()
        self.setMinimumSize(0, 0)
        self.table = None
        self.header_layout = QHBoxLayout()
        self.content_layout = QVBoxLayout()

        self.init_header()
        self.show_table()
        
        layout.addLayout(self.header_layout)
        layout.addLayout(self.content_layout)

        self.setLayout(layout)

    def init_header(self):
        self.add_job_button = QPushButton("Add Job")
        self.add_job_button.setObjectName("jobs-button")
        self.add_job_button.clicked.connect(self.add_job)

        self.delete_job_button = QPushButton("Delete Job")
        self.delete_job_button.setObjectName("jobs-button")
        self.delete_job_button.clicked.connect(self.delete_job)

        self.edit_job_button = QPushButton("Edit Job")
        self.edit_job_button.setObjectName("jobs-button")
        self.edit_job_button.clicked.connect(self.edit_job)

        self.header_layout.addWidget(self.add_job_button)
        self.header_layout.addWidget(self.delete_job_button)
        self.header_layout.addWidget(self.edit_job_button)

    def show_table(self):
        if self.table:
            self.content_layout.removeWidget(self.table)
            self.table.setParent(None)
        self.table = QTableWidget()
        self.table.setMaximumSize(800, 400)
        self.table.setColumnCount(5)
        self.table.setSizePolicy(QtWidgets.QSizePolicy.Maximum, QtWidgets.QSizePolicy.Expanding)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setHorizontalHeaderLabels(["Name", "Price", "Description", "Time", "Category"])
        
        with JobsTable() as jobs_table:
            # Dummy Data:
            jobs_table.add_job(f"Job{random.randint(1, 10000)}",
                               random.randint(1, 10000),
                               f"Job{random.randint(1, 10000)}",
                               random.randint(1, 10000),
                               f"Job{random.randint(1, 10000)}")


            self.data = jobs_table.get_jobs()
            data = self.data
            
            self.table.setRowCount(len(data))

            for row, item in enumerate(data):
                item = dict(item)
                item.pop('id')
                for col, val in enumerate(item.values()):
                    t_item = QTableWidgetItem(str(val))
                    self.table.setItem(row, col, t_item)

            self.content_layout.addWidget(self.table)


    def get_table_item_id(self):
            selected_row= self.table.currentRow()
            if selected_row == -1:
                return
            item_values = []
            for  i in range(self.table.columnCount()):
                item_values.append(self.table.item(selected_row, i).text())

            selected_id = None
            for item in self.data:
                current_item = dict(item)    
                current_item = list(current_item.values())[1:]
                current_item = [str(i) for i in current_item]
                if current_item == item_values:
                    selected_id = dict(item)['id']
            return selected_id        

    def add_job(self):
        inputs = self.show_edit_window("Add job", "Name", "Price" , "Description", "Time" , "Category")
        if not inputs:
            return
        if "" in inputs:
            self.show_modal("Error!","One of the inputs are incorrect!", 1)
            return
        with JobsTable() as jobs_table:
            jobs_table.add_job(inputs[0], inputs[1], inputs[2], inputs[3], inputs[4])
        self.show_table()

    def delete_job(self):
        
        job_id = self.get_table_item_id()
        if job_id is None:
            return 
        with JobsTable() as jobs_table:
            jobs_table.remove_job(job_id)
        self.show_table()

    def edit_job(self):
        selected_row = self.table.currentRow()
        if selected_row == -1:
            return
        edit_values = [self.table.item(selected_row, i).text() for i in range(self.table.columnCount())]
        inputs = self.show_edit_window("Edit job", "Name", "Price", "Description", "Time", "Category",
        values=edit_values)
        if not inputs:
            return
        selected_id = int(self.get_table_item_id())
        with JobsTable() as jobs_table:
            if selected_id:
               jobs_table.update_job(
    selected_id,
    inputs[0],
    inputs[1],
    inputs[2],
    inputs[3],
    inputs[4]
)
        self.show_table()

    