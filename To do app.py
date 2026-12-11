import sys

from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit, QScrollArea, QMessageBox, QShortcut
from PyQt5.QtGui import QKeySequence

import themes

import sqlite3

conn = sqlite3.connect("app_data.db")

cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        task_id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_name VARCHAR CHECK (LENGTH (task_name <= 50) ),
        is_done BOOLEAN NOT NULL DEFAULT 0 CHECK (is_done = 0 or is_done = 1)
    );
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS settings (
        setting_id INTEGER PRIMARY KEY AUTOINCREMENT,
        is_dark_mode BOOLEAN NOT NULL DEFAULT 0 CHECK (is_dark_mode = 0 or is_dark_mode = 1)
    );
""")

cursor.execute("SELECT * FROM tasks;")

data = cursor.fetchall()

print(data)

for name in data:
    print(name[1])
    
cursor.execute("SELECT * FROM settings")

setting_data = cursor.fetchone()

if not setting_data:
    cursor.execute("""
        INSERT INTO settings (setting_id)
        VALUES (1);
    """)

cursor.execute("SELECT * FROM settings")

setting_data = cursor.fetchone()

print(setting_data)

class Home(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Do It!")

        self.tasks = []
        self.tasks_remaining = []
        self.tasks_widgets = []

        self.theme_toggle_condition = True

        #############################################################

        self.wids_lays()

        self.funcs()

        self.load_data()

    def wids_lays(self):
        self.main_wid = QWidget()
        self.main_lay = QVBoxLayout()

        self.main_wid.setLayout(self.main_lay)

        self.setCentralWidget(self.main_wid)

        #############################################################

        self.wid1 = QWidget()
        self.lay1 = QHBoxLayout()

        self.wid1.setLayout(self.lay1)

        self.main_lay.addWidget(self.wid1)

        #############################################################

        self.title_label = QLabel("Do It!")
        self.theme_toggle = QPushButton("🌕")

        self.title_label.setObjectName("title_label")

        self.lay1.addWidget(self.title_label)
        self.lay1.addStretch()
        self.lay1.addWidget(self.theme_toggle)

        #############################################################

        self.wid2 = QWidget()
        self.lay2 = QHBoxLayout()

        self.wid2.setLayout(self.lay2)

        self.main_lay.addWidget(self.wid2)

        #############################################################

        self.task_count = QLabel(f"Number of tasks to do: {len(self.tasks_remaining)}")
        self.input_field = QLineEdit()
        self.add_button = QPushButton("ADD")

        self.task_count.setObjectName("task_count")
        self.add_button.setObjectName("add_button")

        self.lay2.addWidget(self.task_count)
        self.lay2.addWidget(self.input_field)
        self.lay2.addWidget(self.add_button)

        #############################################################

        self.wid3 = QWidget()
        self.lay3 = QHBoxLayout()

        self.wid3.setLayout(self.lay3)

        self.main_lay.addWidget(self.wid3)

        #############################################################

        self.task_name_error = QLabel()
        self.close_error_button = QPushButton("✕")

        self.close_error_button.setObjectName("close_error_button")
        self.task_name_error.setObjectName("task_name_error")

        self.lay3.addWidget(self.task_name_error)
        self.lay3.addWidget(self.close_error_button)
        self.lay3.addStretch()

        self.task_name_error.setHidden(True)
        self.close_error_button.setHidden(True)

        #############################################################

        self.wid4 = QWidget()
        self.lay4 = QVBoxLayout()

        self.wid4.setLayout(self.lay4)

        #############################################################

        self.scroll_area = QScrollArea()
        
        self.scroll_area.setObjectName("scroll_area")
        
        self.main_lay.addWidget(self.scroll_area)

        self.lay4.addStretch()

        self.scroll_area.setWidget(self.wid4)
        self.scroll_area.setWidgetResizable(True)

    def load_data(self):
        for task in data:
            self.add_task(task_id=task[0], task_name=task[1], is_done=task[2], save=False)

        if setting_data[1] == 1:
            self.theme_changer()

        elif setting_data[1] == 0:
            self.theme_toggle_condition = False
            self.theme_changer()

    def task_count_update(self):
        self.task_count.setText(f"Number of tasks to do: {len(self.tasks_remaining)}")

    def tasks_remaining_update(self, name, bool):
        if bool:
            self.tasks_remaining.remove(name)

        elif bool == False:
            self.tasks_remaining.append(name)

        self.task_count_update()

        print(self.tasks_remaining)
        
    def funcs(self):
        self.add_button.clicked.connect(self.add_click)
        self.theme_toggle.clicked.connect(self.theme_changer)
        self.close_error_button.clicked.connect(lambda potato: (self.task_name_error.setHidden(True), self.close_error_button.setHidden(True)))

        self.add_button.setMaximumWidth(100)
        self.close_error_button.setMaximumSize(20, 20)

        self.input_field.setPlaceholderText("Enter a task name")
        self.input_field.setMaxLength(50)
        self.input_field.setMaximumWidth(500)

        self.enter = QShortcut(QKeySequence("Return"), self)
        self.enter.activated.connect(self.add_click)

    def add_click(self):
        task_name = self.input_field.text().lstrip().rstrip()

        if task_name == "":
            self.task_name_error.setHidden(False)
            self.close_error_button.setHidden(False)
            self.task_name_error.setText("Enter task name!")

        elif task_name in self.tasks:
            reply = QMessageBox.warning(
                self,
                "Confirmation",
                "This task already exists!\n"
                "Do you still want to create it?",
                QMessageBox.No,
                QMessageBox.Yes
            )

            if reply == QMessageBox.Yes:
                self.add_task(task_name=task_name, save=True)

            else:
                pass

        else:
            self.add_task(task_name=task_name, save=True)

    def add_task(self, task_name, save, is_done=0, task_id=None):
        if save:
            task_id = self.save_data(task_name=task_name)

        self.tasks.append(task_name)
        self.tasks_remaining.append(task_name)
        
        task = Tasks(id=task_id, name=task_name, is_done=is_done, mainwinodow=self)
        self.lay4.insertWidget(0, task)
        self.tasks_widgets.append(task)

        self.task_name_error.setHidden(True)
        self.close_error_button.setHidden(True)

        self.input_field.clear()
        self.task_name_error.clear()
        
        self.task_count_update()
        
        print(self.tasks)
        print(len(self.tasks))
            
    def save_data(self, task_name):
        cursor.execute(f"""
            INSERT INTO tasks (task_name)
            VALUES (?);
        """, (task_name,))

        cursor.execute("SELECT * FROM tasks;")

        data = cursor.fetchall()

        id = data[-1][0]

        return id

    def remove_task(self, task_id, name, widget):
        print("Before: ", self.tasks)
        print("Before: ", self.tasks_widgets)
        self.tasks.remove(name)
        self.tasks_widgets.remove(widget)

        if name in self.tasks_remaining:
            self.tasks_remaining.remove(name)

        print("After: ", self.tasks)
        print("After: ", self.tasks_widgets)

        cursor.execute(f"""
            DELETE FROM tasks
            WHERE task_id = "{task_id}";
        """)
        
        self.task_count_update()

    def stylings(self):
        self.setStyleSheet(themes.light_mode)

    def theme_changer(self):
        if self.theme_toggle_condition:
            self.setStyleSheet(themes.dark_mode)
            self.theme_toggle_condition = False

            cursor.execute("""
                UPDATE settings
                SET is_dark_mode = 1
                WHERE setting_id = 1;
            """)

            if self.tasks_widgets:
                for task in self.tasks_widgets:
                    task.theme_changer(self.theme_toggle_condition)
            
            else:
                pass

        else:
            self.setStyleSheet(themes.light_mode)
            self.theme_toggle_condition = True

            cursor.execute("""
                UPDATE settings
                SET is_dark_mode = 0
                WHERE setting_id = 1;
            """)

            if self.tasks_widgets:
                for task in self.tasks_widgets:
                    task.theme_changer(self.theme_toggle_condition)
            
            else:
                pass

    def change_task_name(self, old_name, new_name, task_id):
        print("Before: ", self.tasks)

        index = self.tasks.index(old_name)
        self.tasks.remove(old_name)
        self.tasks.insert(index, new_name)

        print("After: ", self.tasks)

        #############################################################

        print("Before: ", self.tasks_remaining)
        
        index = self.tasks_remaining.index(old_name)
        self.tasks_remaining.remove(old_name)
        self.tasks_remaining.insert(index, new_name)

        print("After: ", self.tasks_remaining)

        #############################################################

        cursor.execute(f"""
            UPDATE tasks
            SET task_name = "{new_name}"
            WHERE task_id = {task_id};
        """)

class Tasks(QWidget):
    def __init__(self, id, name, mainwinodow, is_done=0):
        super().__init__()

        self.id = id
        self.name = name
        self.is_done = is_done
        
        self.mainwindow = mainwinodow

        self.main_lay = QVBoxLayout()
        self.setLayout(self.main_lay)

        self.task_wid = QWidget()
        self.main_lay.addWidget(self.task_wid)

        self.task_wid.setFixedHeight(50)

        self.task_lay = QHBoxLayout()

        self.task_wid.setLayout(self.task_lay)

        ############################################################

        self.error_label = QLabel()

        ###########################################################

        self.error_label.setStyleSheet("""
            color: red;
            font-weight: bold;
            font-size: 12px;
        """)

        ############################################################

        self.main_lay.addWidget(self.error_label)

        #############################################################

        self.label = QLabel(self.name)
        self.done = QPushButton("Done")
        self.undone = QPushButton("Undone")
        self.delete_button = QPushButton("Delete")

        ##############################################################
        
        self.edit_name = QLineEdit()
        self.edit_button = QPushButton("Edit")
        self.save_button = QPushButton("Save")

        self.task_lay.addWidget(self.label)
        self.task_lay.addWidget(self.edit_name)
        self.task_lay.addStretch()
        self.task_lay.addWidget(self.edit_button)
        self.task_lay.addWidget(self.save_button)
        self.task_lay.addWidget(self.done)
        self.task_lay.addWidget(self.undone)
        self.task_lay.addWidget(self.delete_button)

        #############################################################

        self.label.setFixedHeight(30)
        self.edit_name.setMaxLength(50)
        self.edit_name.setMaximumWidth(500)
        self.edit_button.setFixedWidth(100)
        self.save_button.setFixedWidth(100)
        self.done.setFixedWidth(100)
        self.undone.setFixedWidth(100)
        self.delete_button.setFixedWidth(100)

        #############################################################

        self.error_label.setHidden(True)
        self.edit_name.setHidden(True)
        self.save_button.setHidden(True)
        self.undone.setHidden(True)

        #############################################################

        self.edit_name.editingFinished.connect(self.save_click)
        self.edit_button.clicked.connect(self.edit_click)
        self.save_button.clicked.connect(self.save_click)
        self.delete_button.clicked.connect(self.delete_click)
        self.done.clicked.connect(self.done_click)
        self.undone.clicked.connect(self.undone_click)

        #############################################################
        
        self.theme_changer(bool=self.mainwindow.theme_toggle_condition)

        if is_done == 1:
            self.done_click()
            
    def delete_click(self):
        reply = QMessageBox.warning(
            None,
            "Comfirmation",
            f"""Are you sure that you want to delete the task "{self.name}"?""",
            QMessageBox.Yes,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.deleteLater()
            self.mainwindow.remove_task(self.id, self.name, self)
            
        else:
            pass

    def done_click(self):
        self.label.setText(''.join([c + '\u0336' for c in self.name]))

        self.edit_button.setHidden(True)
        self.done.setHidden(True)
        self.undone.setHidden(False)

        self.mainwindow.tasks_remaining_update(self.name, True)

        cursor.execute("""
            UPDATE tasks
            SET is_done = 1
            WHERE task_id = ?;
        """, (self.id,))

    def undone_click(self):
        self.label.setText(self.name)

        self.edit_button.setHidden(False)
        self.undone.setHidden(True)
        self.done.setHidden(False)

        self.mainwindow.tasks_remaining_update(self.name, False)

        cursor.execute("""
            UPDATE tasks
            SET is_done = 0
            WHERE task_id = ?;
        """, (self.id,))

    def edit_click(self):
        self.label.setHidden(True)

        self.edit_name.setHidden(False)
        self.done.setHidden(True)
        self.edit_name.setText(self.name)

        self.edit_button.setHidden(True)
        self.save_button.setHidden(False)

    def save_click(self):
        given_name = self.edit_name.text().lstrip().rstrip()
        
        if given_name == "":
            self.error_label.setHidden(False)
            self.error_label.setText("Enter task name!")

        elif given_name in self.mainwindow.tasks:
            if given_name == self.name:
                self.save_edited_name()
            else:
                reply = QMessageBox.warning(
                    self.mainwindow,
                    "Confirmation",
                    "This task already exists!\n"
                    "Do you still want to create it?",
                    QMessageBox.No,
                    QMessageBox.Yes
                )

                if reply == QMessageBox.Yes:
                    self.save_edited_name()
            
                else:
                    pass

        else:
            self.save_edited_name()

    def save_edited_name(self):
        self.old_name = self.name
        self.name = self.edit_name.text().lstrip().rstrip()
    
        self.label.setText(self.name)

        self.error_label.setHidden(True)
        self.label.setHidden(False)
        self.done.setHidden(False)
        self.edit_button.setHidden(False)

        self.edit_name.setHidden(True)
        self.save_button.setHidden(True)

        self.mainwindow.change_task_name(old_name=self.old_name, new_name=self.name, task_id=self.id)

    def theme_changer(self, bool):
        if bool:
            self.task_wid.setStyleSheet("""
                background-color: #FFFFFF;
                border: 1px solid #E1E5EC;
                border-radius: 8px;
            """)

            self.label.setStyleSheet("""
                color: #252B36;
                font-family: Calibri;
                font-weight: bold;
                font-size: 20px;
                border: none;
            """)

            self.edit_name.setStyleSheet("""
                color: #252B36;
                font-family: Calibri;
                font-weight: bold;
                font-size: 18px;
                padding: 5px 10px;
            """)

            self.edit_button.setStyleSheet("""
                QPushButton {
                    background-color: #E0F0FF;
                    color: #1D639B;
                    border: 1px solid #B8DAF8;
                    border-radius: 8px;
                    font-family: Calibri;
                    font-weight: bold;
                    font-size: 16px;
                    padding: 5px 12px;
                }
                QPushButton:hover {
                    background-color: #C9E3FC;
                }
            """)

            self.save_button.setStyleSheet("""
                QPushButton {
                    background-color: #E6E8FF;
                    color: #39429B;
                    border: 1px solid #C2C7F7;
                    border-radius: 8px;
                    font-family: Calibri;
                    font-weight: bold;
                    font-size: 16px;
                    padding: 5px 12px;
                }
                QPushButton:hover {
                    background-color: #D2D6FC;
                }
            """)

            self.done.setStyleSheet("""
                QPushButton {
                    background-color: #DDF5E4;
                    color: #247542;
                    border: 1px solid #B8E5C5;
                    border-radius: 8px;
                    font-family: Calibri;
                    font-weight: bold;
                    font-size: 16px;
                    padding: 5px 12px;
                }
                QPushButton:hover {
                    background-color: #C5EBD0;
                }
            """)

            self.undone.setStyleSheet("""
                QPushButton {
                    background-color: #FFF0D2;
                    color: #94600E;
                    border: 1px solid #F1DCA9;
                    border-radius: 8px;
                    font-family: Calibri;
                    font-weight: bold;
                    font-size: 16px;
                    padding: 5px 12px;
                }
                QPushButton:hover {
                    background-color: #F9E3B5;
                }
            """)

            self.delete_button.setStyleSheet("""
                QPushButton {
                    background-color: #FFE2E2;
                    color: #B52D37;
                    border: 1px solid #F5C0C0;
                    border-radius: 8px;
                    font-family: Calibri;
                    font-weight: bold;
                    font-size: 16px;
                    padding: 5px 12px;
                }
                QPushButton:hover {
                    background-color: #FFCACA;
                }
            """)
        else:
            self.task_wid.setStyleSheet("""
                background-color: #242832;
                border: 1px solid #383E4B;
                border-radius: 8px;
            """)

            self.label.setStyleSheet("""
                color: #EAEAEA;
                font-family: Calibri;
                font-weight: bold;
                font-size: 20px;
                border: none;
            """)

            self.edit_name.setStyleSheet("""
                color: #EAEAEA;
                font-family: Calibri;
                font-weight: bold;
                font-size: 15px;
            """)

            self.edit_button.setStyleSheet("""
                QPushButton {
                    background-color: #25384B;
                    color: #8CC8FF;
                    border: 1px solid #35526E;
                    border-radius: 8px;
                    font-family: Calibri;
                    font-weight: bold;
                    font-size: 16px;
                    padding: 5px 12px;
                }
                QPushButton:hover {
                    background-color: #314C66;
                }
            """)

            self.save_button.setStyleSheet("""
                QPushButton {
                    background-color: #2D304E;
                    color: #A5AEFF;
                    border: 1px solid #424773;
                    border-radius: 8px;
                    font-family: Calibri;
                    font-weight: bold;
                    font-size: 16px;
                    padding: 5px 12px;
                }
                QPushButton:hover {
                    background-color: #3C4069;
                }
            """)

            self.done.setStyleSheet("""
                QPushButton {
                    background-color: #263D32;
                    color: #8BE0A5;
                    border: 1px solid #365C45;
                    border-radius: 8px;
                    font-family: Calibri;
                    font-weight: bold;
                    font-size: 16px;
                    padding: 5px 12px;
                }
                QPushButton:hover {
                    background-color: #345943;
                }
            """)

            self.undone.setStyleSheet("""
                QPushButton {
                    background-color: #493C24;
                    color: #FFD580;
                    border: 1px solid #66532D;
                    border-radius: 8px;
                    font-family: Calibri;
                    font-weight: bold;
                    font-size: 16px;
                    padding: 5px 12px;
                }
                QPushButton:hover {
                    background-color: #63502D;
                }
            """)

            self.delete_button.setStyleSheet("""
                QPushButton {
                    background-color: #482B30;
                    color: #FF929B;
                    border: 1px solid #663940;
                    border-radius: 8px;
                    font-family: Calibri;
                    font-weight: bold;
                    font-size: 16px;
                    padding: 5px 12px;
                }
                QPushButton:hover {
                    background-color: #653840;
                }
            """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    home = Home()
    home.show()
    app.exec_()

conn.commit()
conn.close()