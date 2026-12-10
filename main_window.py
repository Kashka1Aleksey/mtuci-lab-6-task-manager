from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QListWidget,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
    QInputDialog,
)
from PyQt6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Менеджер задач")
        self.setGeometry(100, 100, 600, 400)

        self.label = QLabel("Новая задача")
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название задачи")

        self.add_button = QPushButton("Добавить")
        self.task_list = QListWidget()

        self.delete_button = QPushButton("Удалить")
        self.edit_button = QPushButton("Редактировать")
        self.clear_button = QPushButton("Очистить всё")
        self.delete_completed_button = QPushButton("Удалить выполненные")

        self.counter_label = QLabel("Количество задач: 0")

        self.init_ui()
        self.connect_signals()
        self.update_counter()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.delete_button)
        buttons_layout.addWidget(self.edit_button)
        buttons_layout.addWidget(self.clear_button)

        main_layout.addWidget(self.label)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.delete_completed_button)
        main_layout.addWidget(self.counter_label)

        central_widget.setLayout(main_layout)

    def connect_signals(self):
        self.add_button.clicked.connect(self.add_task)
        self.task_input.returnPressed.connect(self.add_task)
        self.delete_button.clicked.connect(self.delete_task)
        self.edit_button.clicked.connect(self.edit_task)
        self.clear_button.clicked.connect(self.clear_tasks)
        self.delete_completed_button.clicked.connect(self.delete_completed_tasks)
        self.task_list.itemDoubleClicked.connect(self.toggle_task)

    def add_task(self):
        task_text = self.task_input.text().strip()

        if not task_text:
            QMessageBox.warning(
                self,
                "Предупреждение",
                "Введите название задачи!"
            )
            return

        self.task_list.addItem(task_text)
        self.task_input.clear()
        self.update_counter()

    def delete_task(self):
        selected_row = self.task_list.currentRow()

        if selected_row == -1:
            QMessageBox.warning(
                self,
                "Предупреждение",
                "Выберите задачу для удаления!"
            )
            return

        answer = QMessageBox.question(
            self,
            "Подтверждение удаления",
            "Вы действительно хотите удалить эту задачу?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if answer == QMessageBox.StandardButton.Yes:
            self.task_list.takeItem(selected_row)
            self.update_counter()

    def clear_tasks(self):
        answer = QMessageBox.question(
            self,
            "Очистка списка",
            "Вы действительно хотите удалить все задачи?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if answer == QMessageBox.StandardButton.Yes:
            self.task_list.clear()
            self.update_counter()

    def update_counter(self):
        task_count = self.task_list.count()
        self.counter_label.setText(f"Количество задач: {task_count}")

    def toggle_task(self, item):
        font = item.font()
        font.setStrikeOut(not font.strikeOut())
        item.setFont(font)

        if font.strikeOut():
            item.setForeground(Qt.GlobalColor.gray)
        else:
            item.setForeground(Qt.GlobalColor.black)

    def edit_task(self):
        selected_item = self.task_list.currentItem()

        if selected_item is None:
            QMessageBox.warning(
                self,
                "Предупреждение",
                "Выберите задачу для редактирования!"
            )
            return

        old_text = selected_item.text()

        new_text, ok = QInputDialog.getText(
            self,
            "Редактирование задачи",
            "Введите новое название:",
            text=old_text
        )

        if ok and new_text.strip():
            selected_item.setText(new_text.strip())
        elif ok:
            QMessageBox.warning(
                self,
                "Предупреждение",
                "Название задачи не может быть пустым!"
            )

    def delete_completed_tasks(self):
        completed_count = 0

        for index in range(self.task_list.count() - 1, -1, -1):
            item = self.task_list.item(index)

            if item.font().strikeOut():
                self.task_list.takeItem(index)
                completed_count += 1

        self.update_counter()

        QMessageBox.information(
            self,
            "Удаление выполненных задач",
            f"Удалено выполненных задач: {completed_count}"
        )
