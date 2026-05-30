import sqlite3
import pymysql
from PyQt5.QtCore import  QSettings

class Database:
    def __init__(self, dbname: str = "database.db") -> None:
        self.dbname = dbname
        self.table = None
        self.settings = QSettings("Robocode", "RobocodeErpSystem")
        self.is_internal = self.settings.value("internal_db", True, type=bool)

    def init_table(self) -> None:
        if not self.table:
            raise ValueError("Database table is not set!")

        conn = sqlite3.connect(self.dbname)
        cursor = conn.cursor()
        cursor.execute(self.table)
        conn.commit()
        conn.close()

    def __enter__(self):
        self.init_table()
        self.conn = sqlite3.connect(self.dbname)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if self.conn:
            self.conn.commit()
            self.conn.close()


    def connect_cursor(self):
        if self.is_internal:
            self.conn = sqlite3.connect(self.dbname)
            self.conn.row_factory = sqlite3.Row
        else:
            try:
                self.is_internal = False
                self.conn = pymysql.connect(host=self.settings.value("hostaddress", "", type=str),
                                            port=self.settings)
            except Exception as e:
                print(e)



class JobsTable(Database):
    def __init__(self, dbname: str = "database.db") -> None:
        super().__init__(dbname)
        self.table = '''CREATE TABLE IF NOT EXISTS joblist (
                          id INTEGER PRIMARY KEY AUTOINCREMENT,
                          job_name TEXT NOT NULL, 
                          job_price DOUBLE NOT NULL,
                          description TEXT NOT NULL,
                          est_time INT NOT NULL,
                          category TEXT NOT NULL)'''

    def get_jobs(self) -> list:
        self.cursor.execute("""SELECT * FROM joblist""")
        rows = self.cursor.fetchall()
        return rows

    def add_job(self, job_name: str, job_price: float, description: str, est_time: int, category: str) -> None:
        new_job = (job_name, job_price, description, est_time, category)
        self.cursor.execute("""
            INSERT INTO joblist (job_name, job_price, description, est_time, category)
            VALUES (?, ?, ?, ?, ?)
        """, new_job)

    def update_job(self, job_id: int, job_name: str, job_price: float, description: str, est_time: int, category: str) -> None:
        self.cursor.execute("""
            UPDATE joblist 
            SET job_name = ?, job_price = ?, description = ?, est_time = ?, category = ?
            WHERE id = ?
        """, (job_name, job_price, description, est_time, category, job_id))

    def remove_job(self, job_id: int) -> None:
        self.cursor.execute("""
            DELETE FROM joblist WHERE id = ?
        """, (job_id,))
