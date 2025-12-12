import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QTextEdit, QVBoxLayout

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle('Текстовый редактор')

layout = QVBoxLayout()

text_edit = QTextEdit()
layout.addWidget(text_edit)

button = QPushButton('Вывести текст')
button.clicked.connect(lambda: print(text_edit.toPlainText()))

layout.addWidget(button)

window.setLayout(layout)
window.resize(400, 300)
window.show()

sys.exit(app.exec())