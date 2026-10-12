from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QLabel, QLineEdit, QPushButton, QWidget
from stylesheet import StyleSheet


class Vue(QMainWindow):
    def __init__(self):
            super().__init__()
            self.setWindowTitle("Gestionnaire de mots de passe")
            self.resize(1280, 720)
            self.central_widget = QWidget()
            self.setCentralWidget(self.central_widget)
            self.main_layout = QVBoxLayout(self.central_widget)
            self.setStyleSheet(StyleSheet.MAIN)

    def ask_master_password_page(self):
        title = QLabel("Mot de passe principal")
        password = QLineEdit()
        password.setPlaceholderText("Saisissez votre mot de passe")
        password.setEchoMode(QLineEdit.EchoMode.Password)

        error_label = QLabel()
        submit_button = QPushButton("Déverrouiller")

        self.main_layout.addWidget(title)
        self.main_layout.addWidget(password)
        self.main_layout.addWidget(error_label)
        self.main_layout.addWidget(submit_button)

        return password, error_label, submit_button
