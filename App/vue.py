from PySide6.QtWidgets import QMainWindow
from stylesheet import StyleSheet

class Vue(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestionnaire de mots de passe")
        self.resize(1280, 720)
        self.setStyleSheet(StyleSheet.MAIN)
