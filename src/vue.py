from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QLabel, QLineEdit, QPushButton, QWidget, QStackedWidget, QGridLayout, QFrame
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
        grid = QGridLayout(self.main_page)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setSpacing(0)

        # Barre latérale gauche
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar_layout = QVBoxLayout(sidebar)

        for name in ["Paramètres", "Ajouter un mot de passe", "Importer des mots de passe", "Se déconnecter"]:
            button = QPushButton(name)
            sidebar_layout.addWidget(button)

        sidebar_layout.addStretch()

        # Zone de contenu droite
        content = QWidget()
        content_layout = QVBoxLayout(content)

        content_layout.addWidget(QLabel("Bienvenue"))
        content_layout.addWidget(QLabel("Votre coffre-fort est déverrouillé."))
        content_layout.addStretch()

        # Placement dans la grille
        grid.addWidget(sidebar, 0, 0)
        grid.addWidget(content, 0, 1)

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 4)

    def ask_master_password(self):
        return self.password, self.error_label, self.submit_button

    def display(self, page_to_show : int):
        match page_to_show:
            case 0: #login page
                self.pages.setCurrentWidget(self.login_page)
            case 1: #main page
                self.pages.setCurrentWidget(self.main_page)
