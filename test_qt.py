from PySide6.QtWidgets import QApplication, QLabel

app = QApplication([])

window = QLabel("PySide6 is working!")
window.resize(300, 100)
window.show()

app.exec()