from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QHBoxLayout, QVBoxLayout, QLabel, QLineEdit, QPushButton, QWidget, QStackedWidget, QGridLayout, QFrame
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
            self.set_create_password_page()


            self.pages.addWidget(self.login_page)
            self.pages.addWidget(self.main_page)
            self.pages.addWidget(self.create_password_page)

            self.pages.setCurrentWidget(self.login_page)

    def set_welcome_page(self):
        self.login_page = QWidget()
        self.login_page.setObjectName("welcomePage")

        # Layout principal : centre verticalement et horizontalement le contenu
        main_layout = QVBoxLayout(self.login_page)
        main_layout.setContentsMargins(32, 32, 32, 32)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.setSpacing(0)

        # Conteneur central
        card = QFrame()
        card.setObjectName("welcomeCard")
        card.setMaximumWidth(420)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(36, 40, 36, 36)
        card_layout.setSpacing(0)

        # Titre principal
        title = QLabel("Bon retour parmi nous")
        title.setObjectName("welcomeTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setWordWrap(True)

        card_layout.addWidget(title)
        card_layout.addSpacing(8)

        # Sous-titre
        subtitle = QLabel(
            "Déverrouillez votre espace pour continuer."
        )
        subtitle.setObjectName("welcomeSubtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setWordWrap(True)

        card_layout.addWidget(subtitle)
        card_layout.addSpacing(32)

        # Libellé du champ
        password_label = QLabel("Mot de passe")
        password_label.setObjectName("fieldLabel")

        card_layout.addWidget(password_label)
        card_layout.addSpacing(8)

        # Champ de saisie
        self.password = QLineEdit()
        self.password.setObjectName("passwordInput")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.password.setPlaceholderText("Saisissez votre mot de passe")
        self.password.setMinimumHeight(46)
        self.password.setClearButtonEnabled(True)

        card_layout.addWidget(self.password)
        card_layout.addSpacing(12)

        # Bouton principal
        self.submit_button = QPushButton("Déverrouiller")
        self.submit_button.setObjectName("unlockButton")
        self.submit_button.setMinimumHeight(46)
        self.submit_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )
        self.submit_button.setDefault(True)

        card_layout.addWidget(self.submit_button)
        card_layout.addSpacing(20)

        # Message d'erreur
        self.error_label = QLabel()
        self.error_label.setObjectName("errorLabel")
        self.error_label.setWordWrap(True)
        self.error_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.error_label.hide()
        self.password.textChanged.connect(self.error_label.hide)

        card_layout.addWidget(self.error_label)
        card_layout.addSpacing(16)

        # La carte reste centrée et ne s'étire pas sur toute la fenêtre
        card_wrapper = QHBoxLayout()
        card_wrapper.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_wrapper.addWidget(card)

        main_layout.addLayout(card_wrapper)

        # Entrée clavier = clic sur le bouton
        self.password.returnPressed.connect(
            self.submit_button.click
        )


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

    def set_create_password_page(self):
        self.create_password_page = QWidget()
        main_layout = QVBoxLayout(self.create_password_page)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Même carte centrée que la page de connexion
        card = QFrame()
        card.setObjectName("welcomeCard")
        card.setMaximumWidth(420)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(36, 40, 36, 36)

        title = QLabel("Bienvenue")
        title.setObjectName("welcomeTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel(
            "Créez votre mot de passe principal. Il protège votre coffre-fort, "
            "faites VRAIMENT attention quoi."
        )
        subtitle.setObjectName("welcomeSubtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setWordWrap(True)

        self.new_password = self._password_field("Mot de passe principal")
        self.new_password_confirmation = self._password_field("Confirmer le mot de passe")

        self.create_button = QPushButton("Créer le coffre-fort")
        self.create_button.setObjectName("unlockButton")
        self.create_button.setMinimumHeight(46)
        self.create_button.setCursor(Qt.CursorShape.PointingHandCursor)

        self.create_error_label = QLabel()
        self.create_error_label.setObjectName("errorLabel")
        self.create_error_label.setWordWrap(True)

        card_layout.addWidget(title)
        card_layout.addSpacing(8)
        card_layout.addWidget(subtitle)
        card_layout.addSpacing(32)
        card_layout.addWidget(self.new_password)
        card_layout.addSpacing(12)
        card_layout.addWidget(self.new_password_confirmation)
        card_layout.addSpacing(12)
        card_layout.addWidget(self.create_button)
        card_layout.addSpacing(20)
        card_layout.addWidget(self.create_error_label)

        main_layout.addWidget(card)

    def _password_field(self, placeholder: str) -> QLineEdit:
        field = QLineEdit()
        field.setObjectName("passwordInput")
        field.setEchoMode(QLineEdit.EchoMode.Password)
        field.setPlaceholderText(placeholder)
        field.setMinimumHeight(46)
        return field

    def ask_master_password(self):
        return self.password, self.error_label, self.submit_button

    def ask_new_master_password(self):
        return self.new_password, self.new_password_confirmation, self.create_error_label, self.create_button


    def display(self, page_to_show : int):
        match page_to_show:
            case 0: #login page
                self.pages.setCurrentWidget(self.login_page)
            case 1: #main page
                self.pages.setCurrentWidget(self.main_page)
            case 2: #create master password page
                self.pages.setCurrentWidget(self.create_password_page)

