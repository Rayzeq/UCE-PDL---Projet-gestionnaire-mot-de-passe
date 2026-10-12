from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QLabel, QLineEdit, QPushButton, QWidget, QStackedWidget
from stylesheet import StyleSheet


class Vue(QMainWindow):
    def __init__(self):
            super().__init__()
            self.setWindowTitle("Gestionnaire de mots de passe")
            self.resize(1280, 720)
            self.setStyleSheet(StyleSheet.MAIN)

            self.pages = QStackedWidget()
            self.setCentralWidget(self.pages)

            self.set_welcome_page()
            self.set_main_page()

            self.pages.addWidget(self.login_page)
            self.pages.addWidget(self.main_page)

            self.pages.setCurrentWidget(self.login_page)

    def set_welcome_page(self):
        self.login_page = QWidget()
        layout = QVBoxLayout(self.login_page)

        layout.addWidget(QLabel("Page d'accueil"))
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.password.setPlaceholderText("Mot de passe")
        self.error_label = QLabel()
        self.submit_button = QPushButton("Déverrouiller")

        layout.addWidget(self.password)
        layout.addWidget(self.error_label)
        layout.addWidget(self.submit_button)

    def set_main_page(self):
        self.main_page = QWidget()
        layout = QVBoxLayout(self.main_page)
        layout.addWidget(QLabel("Page principale"))

    def ask_master_password(self):
        return self.password, self.error_label, self.submit_button

    def display(self, page_to_show : int):
        match page_to_show:
            case 0: #login page
                self.pages.setCurrentWidget(self.login_page)
            case 1: #main page
                self.pages.setCurrentWidget(self.main_page)
