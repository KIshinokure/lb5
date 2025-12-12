import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextEdit, QLineEdit

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle('Чат')
window.resize(300, 400)

layout = QVBoxLayout()

chat = QTextEdit()
chat.setReadOnly(True)
layout.addWidget(chat)

input_field = QLineEdit()

def add_message():
    text = input_field.text()
    if text:
        chat.append(f'>> {text}')
        input_field.clear()

input_field.returnPressed.connect(add_message)
layout.addWidget(input_field)

window.setLayout(layout)
window.show()

sys.exit(app.exec())