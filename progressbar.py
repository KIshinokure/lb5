import sys
from PySide6.QtWidgets import QApplication, QWidget, QProgressBar, QPushButton, QVBoxLayout
from PySide6.QtCore import QTimer

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle('Прогресс-бар')
window.resize(300, 100)

layout = QVBoxLayout()

progress = QProgressBar()
layout.addWidget(progress)

button = QPushButton('Старт')
layout.addWidget(button)

def start():
    for i in range(101):
        progress.setValue(i)
        QApplication.processEvents()
        QTimer.singleShot(20, lambda: None)

button.clicked.connect(start)

window.setLayout(layout)
window.show()

sys.exit(app.exec())