from PySide6.QtWidgets import QApplication, QFileDialog

app = QApplication(sys.argv)

file_path, _ = QFileDialog.getOpenFileName(
    None,
    'Выберите файл',
    '',
    'Все файлы (*.*)'
)

if file_path:
    print(f'Выбран файл: {file_path}')
else:
    print('Файл не выбран')

app.quit()