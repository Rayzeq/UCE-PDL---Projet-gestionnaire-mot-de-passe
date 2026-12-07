import os
import random

from PySide6.QtCore import QEvent, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QClipboard, QIcon, QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QDialog,
    QFileDialog,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from model.generator import (
    DEFAULT_PASSWORD_LENGTH,
    MAX_PASSWORD_LENGTH,
    MIN_PASSWORD_LENGTH,
)
from model.storage import PasswordEntry
from stylesheet import StyleSheet


class PasswordRow(QFrame):
    clicked = Signal()
    double_clicked = Signal()

    def __init__(self, password: PasswordEntry):
        super().__init__()
        self.password = password
        self.selected = False
        self.setProperty("selected", False)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit()
            event.accept()
            return

        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.double_clicked.emit()
            event.accept()
            return

        super().mouseDoubleClickEvent(event)

    def set_selected(self, selected: bool):
        if self.selected == selected:
            return

        self.selected = selected
        self.setProperty("selected", selected)
        self.style().unpolish(self)
        self.style().polish(self)
        self.update()


class Vue(QMainWindow):
    password_selected = Signal(object)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestionnaire de mots de passe")
        self.resize(1280, 720)
        self.setStyleSheet(StyleSheet.MAIN)

        self.selected_password: PasswordEntry | None = None
        self._password_rows: list[PasswordRow] = []

        self.pages = QStackedWidget()
        self.setCentralWidget(self.pages)

        self.set_login_page()
        self.set_main_page()
        self.set_add_new_pwd_sub_page()
        self.set_create_password_page()
        self.set_change_master_password_dialog()
        self.set_generate_password_dialog()
        self.set_keyboard_navigation()

        self.pages.addWidget(self.login_page)
        self.pages.addWidget(self.main_page)
        self.pages.addWidget(self.create_password_page)

        self.pages.setCurrentWidget(self.login_page)

        self.shortcut_ctrl_c = QShortcut(QKeySequence("Ctrl+C"), self)
        self.shortcut_ctrl_c.activated.connect(
            lambda: (
                self.copy_temporarily(self.selected_password["password"])
                if self.selected_password
                else None
            ),
        )

        self.shortcut_ctrl_l = QShortcut(QKeySequence("Ctrl+L"), self)
        self.shortcut_ctrl_l.activated.connect(
            lambda: (
                self.copy(self.selected_password["username"])
                if self.selected_password
                else None
            ),
        )

        # Verrouillage automatique après une période d'inactivité
        self.auto_lock_timer = QTimer(self)
        self.auto_lock_timer.setSingleShot(True)
        self.auto_lock_timer.timeout.connect(self._auto_lock_on_timeout)

        # Toute interaction avec l'application remet le compte à rebours à zéro
        QApplication.instance().installEventFilter(self)

    def set_login_page(self):
        self.login_page = QWidget()
        self.login_page.setObjectName("welcomePage")

        main_layout = QVBoxLayout(self.login_page)
        main_layout.setContentsMargins(32, 32, 32, 32)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.setSpacing(0)

        card = QFrame()
        card.setObjectName("welcomeCard")
        card.setMaximumWidth(420)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(36, 40, 36, 36)
        card_layout.setSpacing(0)

        title = QLabel("Bon retour parmi nous")
        title.setObjectName("welcomeTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setWordWrap(True)

        card_layout.addWidget(title)
        card_layout.addSpacing(8)

        subtitle = QLabel(
            "Déverrouillez votre espace pour continuer.",
        )
        subtitle.setObjectName("welcomeSubtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setWordWrap(True)

        card_layout.addWidget(subtitle)
        card_layout.addSpacing(32)

        password_label = QLabel("Mot de passe")
        password_label.setObjectName("fieldLabel")

        card_layout.addWidget(password_label)
        card_layout.addSpacing(8)

        self.login_password = QLineEdit()
        self.login_password.setObjectName("passwordInput")
        self.login_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.login_password.setPlaceholderText("Saisissez votre mot de passe")
        self.login_password.setMinimumHeight(46)
        self.login_password.setClearButtonEnabled(True)

        card_layout.addWidget(self.login_password)
        card_layout.addSpacing(12)

        self.login_button = QPushButton("Déverrouiller")
        self.login_button.setObjectName("unlockButton")
        self.login_button.setMinimumHeight(46)
        self.login_button.setCursor(
            Qt.CursorShape.PointingHandCursor,
        )
        self.login_button.setDefault(True)

        card_layout.addWidget(self.login_button)
        card_layout.addSpacing(20)

        self.login_error_label = QLabel()
        self.login_error_label.setObjectName("errorLabel")
        self.login_error_label.setWordWrap(True)
        self.login_error_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.login_error_label.hide()
        self.login_password.textChanged.connect(self.login_error_label.hide)

        card_layout.addWidget(self.login_error_label)
        card_layout.addSpacing(16)

        # La carte reste centrée et ne s'étire pas sur toute la fenêtre
        card_wrapper = QHBoxLayout()
        card_wrapper.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_wrapper.addWidget(card)

        main_layout.addLayout(card_wrapper)

        self.login_password.returnPressed.connect(
            self.login_button.click,
        )

    def set_main_page(self):
        self.main_page = QWidget()
        grid = QGridLayout(self.main_page)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar_layout = QVBoxLayout(sidebar)

        self.settings_button = QPushButton("Paramètres")
        sidebar_layout.addWidget(self.settings_button)

        self.ask_add_new_mdp_button = QPushButton("Ajouter un mot de passe")
        sidebar_layout.addWidget(self.ask_add_new_mdp_button)

        self.generate_password_button = QPushButton("Générer un mot de passe")
        self.generate_password_button.setToolTip(
            "Ouvrir le générateur de mots de passe",
        )
        self.generate_password_button.clicked.connect(
            lambda: self.open_password_generator(),
        )
        sidebar_layout.addWidget(self.generate_password_button)

        button = QPushButton("Importer des mots de passe")
        button.clicked.connect(self.prompt_import)
        sidebar_layout.addWidget(button)

        logout_button = QPushButton("Se déconnecter")
        self.logout_button = logout_button
        sidebar_layout.addWidget(logout_button)

        sidebar_layout.addStretch()

        # Zone de contenu droite
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        scroll_area.setMinimumSize(0, 0)

        content = QWidget()
        scroll_area.setWidget(content)

        self.password_list_layout = QVBoxLayout(content)

        grid.addWidget(sidebar, 0, 0)
        grid.addWidget(scroll_area, 0, 1)

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 4)

    def set_add_new_pwd_sub_page(self):
        self.dialog = QDialog(self)
        self.dialog.setWindowTitle("Ajouter un mot de passe")
        self.dialog.setFixedSize(640, 480)

        layout = QVBoxLayout(self.dialog)
        layout.setSpacing(10)

        self.add_new_mdp_name_input = QLineEdit()
        self.add_new_mdp_name_input.setObjectName("nameInput")
        self.add_new_mdp_name_input.setPlaceholderText("Nom (ex. Gmail)")

        self.add_new_mdp_url_input = QLineEdit()
        self.add_new_mdp_url_input.setObjectName("urlInput")
        self.add_new_mdp_url_input.setPlaceholderText(
            "URL (ex. https://mail.google.com)",
        )

        self.add_new_mdp_username_input = QLineEdit()
        self.add_new_mdp_username_input.setObjectName("usernameInput")
        self.add_new_mdp_username_input.setPlaceholderText("Nom d'utilisateur")

        self.add_new_mdp_password_input = QLineEdit()
        self.add_new_mdp_password_input.setObjectName("passwordInput")
        self.add_new_mdp_password_input.setEchoMode(
            QLineEdit.EchoMode.Password,
        )
        self.add_new_mdp_password_input.setPlaceholderText("Mot de passe")

        self.add_new_mdp_show_password_checkbox = QCheckBox(
            "Afficher le mot de passe",
        )
        self.add_new_mdp_show_password_checkbox.toggled.connect(
            lambda checked: self.add_new_mdp_password_input.setEchoMode(
                QLineEdit.EchoMode.Normal if checked else QLineEdit.EchoMode.Password,
            ),
        )

        self.add_new_mdp_generate_button = QPushButton("Générer")
        self.add_new_mdp_generate_button.setToolTip(
            "Générer un mot de passe avec les paramètres de votre choix",
        )
        self.add_new_mdp_generate_button.clicked.connect(
            lambda: self.open_password_generator(self.add_new_mdp_password_input),
        )

        self.add_new_mdp_error_label = QLabel()
        self.add_new_mdp_error_label.setObjectName("errorLabel")
        self.add_new_mdp_error_label.hide()

        self.add_new_mdp_password_input.textChanged.connect(
            self.add_new_mdp_error_label.hide,
        )

        self.add_new_mdp_submit_button = QPushButton("Enregistrer")
        self.add_new_mdp_submit_button.setObjectName("unlockButton")
        self.add_new_mdp_submit_button.clicked.connect(self.dialog.accept)

        self.add_new_mdp_cancel_button = QPushButton("Annuler")
        self.add_new_mdp_cancel_button.clicked.connect(self.dialog.reject)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.add_new_mdp_cancel_button)
        buttons_layout.addWidget(self.add_new_mdp_submit_button)

        password_layout = QHBoxLayout()
        password_layout.addWidget(self.add_new_mdp_password_input)
        password_layout.addWidget(self.add_new_mdp_generate_button)

        layout.addWidget(self.add_new_mdp_name_input)
        layout.addWidget(self.add_new_mdp_url_input)
        layout.addWidget(self.add_new_mdp_username_input)
        layout.addLayout(password_layout)
        layout.addWidget(self.add_new_mdp_show_password_checkbox)
        layout.addWidget(self.add_new_mdp_error_label)
        layout.addLayout(buttons_layout)

    def reset_add_new_pwd_form(self):
        """Vide le formulaire pour repartir d'une fenêtre propre."""
        self.add_new_mdp_name_input.clear()
        self.add_new_mdp_url_input.clear()
        self.add_new_mdp_username_input.clear()
        self.add_new_mdp_password_input.clear()

        self.add_new_mdp_error_label.clear()
        self.add_new_mdp_error_label.hide()

        # Remet l'affichage masqué, sans laisser la case cochée d'une ouverture
        # précédente.
        self.add_new_mdp_show_password_checkbox.setChecked(False)
        self.add_new_mdp_password_input.setEchoMode(QLineEdit.EchoMode.Password)

    def display_add_new_pwd_sub_page(self):
        self.reset_add_new_pwd_form()
        self.dialog.exec()

    def refresh_passwords(self):
        while (child := self.password_list_layout.takeAt(0)) is not None:
            if (widget := child.widget()) is not None:
                widget.deleteLater()

        passwords = self.controleur.get_passwords()

        # Garde la sélection si l'entrée existe toujours.
        self.selected_password = next(
            (password for password in passwords if password == self.selected_password),
            None,
        )

        self._password_rows = []
        for password in passwords:
            row = self.make_password_row(password)
            self._password_rows.append(row)
            self.password_list_layout.addWidget(row)
        self.password_list_layout.addStretch()

        self._apply_selection()

    def make_password_row(self, password: PasswordEntry) -> PasswordRow:
        row = PasswordRow(password)
        row.setObjectName("card")
        row.setCursor(Qt.CursorShape.PointingHandCursor)
        row.setToolTip("Double-cliquez pour voir les détails.")

        row_layout = QHBoxLayout(row)
        row_layout.setContentsMargins(16, 12, 16, 12)

        name_label = QLabel(password["name"])
        name_label.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents,
        )
        row_layout.addWidget(name_label)
        row_layout.addStretch()

        current_dir = os.path.dirname(os.path.abspath(__file__))

        icon_pwd_path = os.path.abspath(
            os.path.join(current_dir, "../icons/copie_mdp.png"),
        )
        icon_pwd = QIcon(icon_pwd_path)

        if icon_pwd.isNull():
            print(
                f"ERREUR : Impossible de charger l'icône à l'emplacement :"
                f" {icon_pwd_path}",
            )

        cp_pwd_button = QPushButton("")
        cp_pwd_button.setIcon(icon_pwd)
        cp_pwd_button.setIconSize(QSize(32, 32))
        # Optionnel : forcer une taille minimale pour être sûr que le bouton s'affiche bien
        cp_pwd_button.setFixedSize(40, 40)
        cp_pwd_button.setToolTip("Cliquer pour copier le mot de passe")
        row_layout.addWidget(cp_pwd_button)

        icon_id_path = os.path.abspath(
            os.path.join(current_dir, "../icons/copie_utilisateur.png"),
        )
        icon_id = QIcon(icon_id_path)

        if icon_id.isNull():
            print(
                f"ERREUR : Impossible de charger l'icône à l'emplacement :"
                f" {icon_id_path}",
            )

        cp_id_button = QPushButton("")
        cp_id_button.setIcon(icon_id)
        cp_id_button.setIconSize(QSize(32, 32))
        cp_id_button.setFixedSize(40, 40)
        cp_id_button.setToolTip("Cliquer pour copier le nom d'utilisateur")

        row_layout.addWidget(cp_id_button)

        delete_button = QPushButton("Supprimer")
        delete_button.setObjectName("danger")
        delete_button.setToolTip("Supprimer ce mot de passe")
        delete_button.setCursor(Qt.CursorShape.PointingHandCursor)
        row_layout.addWidget(delete_button)

        cp_pwd_button.clicked.connect(
            lambda: self.copy_temporarily(password["password"]),
        )
        cp_id_button.clicked.connect(lambda: self.copy(password["username"]))
        delete_button.clicked.connect(
            lambda _checked=False, entry=password: self.confirm_delete_password(
                entry,
            ),
        )

        row.clicked.connect(
            lambda entry=password: self.select_password(entry),
        )
        row.double_clicked.connect(
            lambda entry=password: self.show_password_details(entry),
        )
        return row

    def copy_temporarily(self, entry_to_copy):
        clipboard = QApplication.clipboard()
        clipboard.setText(entry_to_copy)
        QTimer.singleShot(30000, self, lambda: self.clear_clipboard(clipboard))

    def clear_clipboard(self, clipboard: QClipboard):
        clipboard.clear(QClipboard.Mode.Clipboard)

    def copy(self, text: str):
        clipboard = QApplication.clipboard()
        clipboard.setText(text)

    def confirm_delete_password(self, password: PasswordEntry):
        answer = QMessageBox.question(
            self,
            "Supprimer un mot de passe",
            f"Voulez-vous vraiment supprimer « {password['name']} » ?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        self.controleur.delete_password(password)

        if self.selected_password == password:
            self.selected_password = None

        self.refresh_passwords()

    def select_password(self, password: PasswordEntry | None):
        self.selected_password = password
        self._apply_selection()
        if password is not None:
            self.password_selected.emit(password)

    def _apply_selection(self):
        for row in self._password_rows:
            row.set_selected(row.password == self.selected_password)

    def set_keyboard_navigation(self):
        # Flèches haut / bas pour changer la ligne sélectionnée dans la liste
        up_shortcut = QShortcut(QKeySequence(Qt.Key.Key_Up), self.main_page)
        up_shortcut.activated.connect(lambda: self.move_selection(-1))

        down_shortcut = QShortcut(QKeySequence(Qt.Key.Key_Down), self.main_page)
        down_shortcut.activated.connect(lambda: self.move_selection(1))

    def move_selection(self, step: int):
        # Rien ne se passe tant qu'aucune ligne n'est sélectionnée
        if self.selected_password is None:
            return

        passwords = [row.password for row in self._password_rows]
        index = passwords.index(self.selected_password) + step

        # On s'arrête en haut et en bas de la liste
        if 0 <= index < len(self._password_rows):
            row = self._password_rows[index]
            self.select_password(row.password)
            # Fait défiler la liste pour que la ligne reste visible
            self.main_page.findChild(QScrollArea).ensureWidgetVisible(row)

    def show_password_details(self, password: PasswordEntry):
        dialog = QDialog(self)
        dialog.setObjectName("passwordDetailsDialog")
        dialog.setWindowTitle("Détails du mot de passe")
        dialog.setModal(True)
        dialog.setMinimumWidth(480)

        layout = QVBoxLayout(dialog)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(10)

        title = QLabel(password["name"])
        title.setObjectName("title")
        layout.addWidget(title)
        layout.addSpacing(8)

        site_input = self._add_detail_field(layout, "Site", password["site"])
        username_input = self._add_detail_field(
            layout,
            "Nom d'utilisateur",
            password["username"],
        )
        password_input = self._add_detail_field(
            layout,
            "Mot de passe",
            password["password"],
            password=True,
        )

        show_password_checkbox = QCheckBox("Afficher le mot de passe")

        def toggle_password(checked):
            if checked:
                password_input.setText(password_input.real_password)
            else:
                possible_lengths = [
                    n for n in range(8, 21) if n != len(password_input.real_password)
                ]

                display_length = random.choice(possible_lengths)
                password_input.masked_password = "●" * display_length
                password_input.setText(password_input.masked_password)

            password_input.setCursorPosition(0)

        show_password_checkbox.toggled.connect(toggle_password)

        layout.addWidget(show_password_checkbox)
        layout.addSpacing(8)

        self._add_edit_controls(
            dialog,
            layout,
            password,
            site_input,
            username_input,
            password_input,
        )

        close_button = QPushButton("Fermer")
        close_button.setObjectName("primary")
        close_button.clicked.connect(dialog.accept)

        buttons_layout = QHBoxLayout()
        buttons_layout.addStretch()
        buttons_layout.addWidget(close_button)

        layout.addLayout(buttons_layout)

        self.password_details_dialog = dialog
        dialog.finished.connect(dialog.deleteLater)
        dialog.open()

    def _add_edit_controls(
        self,
        dialog: QDialog,
        layout: QVBoxLayout,
        password: PasswordEntry,
        site_input: QLineEdit,
        username_input: QLineEdit,
        password_input: QLineEdit,
    ):
        # Champ "Titre" ajouté en haut de la fenêtre
        name_label = QLabel("Titre")
        name_label.setObjectName("fieldLabel")
        name_input = QLineEdit(password["name"])
        layout.insertWidget(1, name_label)
        layout.insertWidget(2, name_input)

        # Champ "Nouveau mot de passe" sous le mot de passe actuel et sa case "Afficher",
        # le mot de passe actuel reste en lecture seule
        new_password_label = QLabel("Nouveau mot de passe")
        new_password_label.setObjectName("fieldLabel")
        new_password_input = QLineEdit()
        new_password_input.setPlaceholderText("Laisser vide pour garder l'actuel")
        generate_new_password_button = QPushButton("Générer")
        generate_new_password_button.setToolTip(
            "Générer un mot de passe avec les paramètres de votre choix",
        )
        generate_new_password_button.clicked.connect(
            lambda: self.open_password_generator(
                new_password_input,
                mark_as_changed,
            ),
        )

        new_password_layout = QHBoxLayout()
        new_password_layout.addWidget(new_password_input)
        new_password_layout.addWidget(generate_new_password_button)

        position = layout.indexOf(password_input) + 2
        layout.insertWidget(position, new_password_label)
        layout.insertLayout(position + 1, new_password_layout)

        fields = (name_input, site_input, username_input, new_password_input)

        error_label = QLabel()
        error_label.setObjectName("errorLabel")
        error_label.setWordWrap(True)
        error_label.hide()

        # Grisé tant que rien n'a été modifié
        save_button = QPushButton("Enregistrer")
        save_button.setEnabled(False)

        def mark_as_changed():
            # Le bouton devient vert pour montrer qu'il faut enregistrer
            save_button.setEnabled(True)
            save_button.setObjectName("success")
            save_button.style().unpolish(save_button)
            save_button.style().polish(save_button)

        def save():
            # Si "Nouveau mot de passe" est vide, on garde le mot de passe actuel
            new_password = new_password_input.text()
            if not new_password:
                new_password = password_input.real_password

            try:
                self.controleur.edit_password(
                    password,
                    name_input.text(),
                    site_input.text(),
                    username_input.text(),
                    new_password,
                )
            except ValueError as error:
                error_label.setText("Erreur : " + str(error))
                error_label.show()
                return

            dialog.accept()
            self.refresh_passwords()

        for field in fields:
            field.setReadOnly(False)
            # textEdited ne réagit qu'à ce que tape l'utilisateur
            field.textEdited.connect(mark_as_changed)
            # Entrée enregistre, seulement si le bouton est actif
            field.returnPressed.connect(save_button.click)

        save_button.clicked.connect(save)

        edit_layout = QHBoxLayout()
        edit_layout.addWidget(save_button)
        edit_layout.addStretch()

        layout.addWidget(error_label)
        layout.addLayout(edit_layout)

    def _add_detail_field(
        self,
        layout: QVBoxLayout,
        label_text: str,
        value: str,
        *,
        password: bool = False,
    ) -> QLineEdit:

        label = QLabel(label_text)
        label.setObjectName("fieldLabel")

        field = QLineEdit(value)
        field.setReadOnly(True)
        field.setCursorPosition(0)

        if password:
            field.setEchoMode(QLineEdit.EchoMode.Normal)

            possible_lengths = [n for n in range(8, 21) if n != len(value)]

            display_length = random.choice(possible_lengths)
            field.real_password = value
            field.masked_password = "●" * display_length

            field.setText(field.masked_password)

        layout.addWidget(label)
        layout.addWidget(field)

        return field

    def prompt_import(self):
        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Sélectionner le fichier de mots de passe",
            "",
            "Fichiers JSON (*.json);;Tous les fichiers (*)",
        )

        if filename:
            self.controleur.import_passwords(filename)
            self.refresh_passwords()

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
            "faites VRAIMENT attention quoi.",
        )
        subtitle.setObjectName("welcomeSubtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setWordWrap(True)

        self.new_password = self._password_field("Mot de passe principal")
        self.new_password_confirmation = self._password_field(
            "Confirmer le mot de passe",
        )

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

    def set_change_master_password_dialog(self):
        self.change_master_password_dialog = QDialog(self)
        dialog = self.change_master_password_dialog
        dialog.setWindowTitle("Paramètres")
        dialog.setFixedSize(460, 600)

        layout = QVBoxLayout(dialog)
        layout.setContentsMargins(36, 32, 36, 32)
        layout.setSpacing(10)

        # --- Verrouillage automatique ---
        auto_lock_title = QLabel("Verrouillage automatique")
        auto_lock_title.setObjectName("heading")
        layout.addWidget(auto_lock_title)
        layout.addSpacing(4)

        self.auto_lock_checkbox = QCheckBox(
            "Verrouiller après une période d'inactivité",
        )
        layout.addWidget(self.auto_lock_checkbox)

        delay_layout = QHBoxLayout()
        delay_label = QLabel("Délai (minutes)")
        self.auto_lock_minutes = QSpinBox()
        self.auto_lock_minutes.setRange(1, 240)
        self.auto_lock_minutes.setSuffix(" min")
        self.auto_lock_minutes.setMinimumWidth(110)
        delay_layout.addWidget(delay_label)
        delay_layout.addStretch()
        delay_layout.addWidget(self.auto_lock_minutes)
        layout.addLayout(delay_layout)

        self.auto_lock_checkbox.toggled.connect(self._on_auto_lock_toggled)
        self.auto_lock_minutes.valueChanged.connect(
            self._on_auto_lock_minutes_changed,
        )

        layout.addSpacing(12)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setFrameShadow(QFrame.Shadow.Sunken)
        layout.addWidget(separator)

        # --- Changement du mot de passe principal ---
        master_title = QLabel("Mot de passe principal")
        master_title.setObjectName("heading")
        layout.addWidget(master_title)
        layout.addSpacing(4)

        self.old_master_password = self._password_field("Ancien mot de passe")
        self.changed_master_password = self._password_field("Nouveau mot de passe")
        self.changed_master_password_confirmation = self._password_field(
            "Confirmer le nouveau mot de passe",
        )

        self.change_master_password_error_label = QLabel()
        self.change_master_password_error_label.setObjectName("errorLabel")
        self.change_master_password_error_label.setWordWrap(True)
        self.change_master_password_error_label.hide()

        # Pas de dialog.accept ici : le contrôleur ferme la fenêtre si le changement réussit
        self.change_master_password_button = QPushButton("Changer")
        self.change_master_password_button.setObjectName("unlockButton")
        self.change_master_password_button.setMinimumHeight(46)

        cancel_button = QPushButton("Annuler")
        cancel_button.clicked.connect(dialog.reject)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(cancel_button)
        buttons_layout.addWidget(self.change_master_password_button)

        layout.addWidget(self.old_master_password)
        layout.addWidget(self.changed_master_password)
        layout.addWidget(self.changed_master_password_confirmation)
        layout.addWidget(self.change_master_password_error_label)
        layout.addStretch()
        layout.addLayout(buttons_layout)

    def show_change_master_password_dialog(self):
        self.old_master_password.clear()
        self.changed_master_password.clear()
        self.changed_master_password_confirmation.clear()
        self.change_master_password_error_label.hide()

        enabled, minutes = self.controleur.get_auto_lock_settings()
        self.auto_lock_checkbox.blockSignals(True)
        self.auto_lock_minutes.blockSignals(True)
        self.auto_lock_checkbox.setChecked(enabled)
        self.auto_lock_minutes.setValue(minutes)
        self.auto_lock_minutes.setEnabled(enabled)
        self.auto_lock_checkbox.blockSignals(False)
        self.auto_lock_minutes.blockSignals(False)

        self.change_master_password_dialog.exec()

    def _on_auto_lock_toggled(self, enabled: bool):
        self.auto_lock_minutes.setEnabled(enabled)
        self._save_auto_lock_settings()

    def _on_auto_lock_minutes_changed(self, _minutes: int):
        if self.auto_lock_checkbox.isChecked():
            self._save_auto_lock_settings()

    def _save_auto_lock_settings(self):
        self.controleur.set_auto_lock_settings(
            self.auto_lock_checkbox.isChecked(),
            self.auto_lock_minutes.value(),
        )
        self.start_auto_lock()

    def start_auto_lock(self):
        """(Re)démarre le compte à rebours du verrouillage automatique."""
        if self.pages.currentWidget() is not self.main_page:
            self.auto_lock_timer.stop()
            return

        enabled, minutes = self.controleur.get_auto_lock_settings()
        if not enabled:
            self.auto_lock_timer.stop()
            return

        self.auto_lock_timer.setInterval(minutes * 60 * 1000)
        self.auto_lock_timer.start()

    def stop_auto_lock(self):
        self.auto_lock_timer.stop()

    def _auto_lock_on_timeout(self):
        if self.pages.currentWidget() is self.main_page:
            self.controleur.logout()

    def eventFilter(self, watched, event):
        # Toute interaction remet le délai d'inactivité à zéro
        if event.type() in (
            QEvent.Type.MouseButtonPress,
            QEvent.Type.KeyPress,
            QEvent.Type.Wheel,
        ):
            if self.auto_lock_timer.isActive():
                self.auto_lock_timer.start()

        return super().eventFilter(watched, event)

    def lock(self):
        """Verrouille l'interface et efface les données sensibles affichées."""
        self.stop_auto_lock()

        for dialog in self.findChildren(QDialog):
            dialog.reject()

        self.selected_password = None
        self._password_rows = []

        while (child := self.password_list_layout.takeAt(0)) is not None:
            if (widget := child.widget()) is not None:
                widget.deleteLater()

        self.login_password.clear()
        self.login_error_label.hide()

        # Efface les mots de passe encore saisis dans les formulaires
        self.add_new_mdp_password_input.clear()
        self.old_master_password.clear()
        self.changed_master_password.clear()
        self.changed_master_password_confirmation.clear()

        self.display(0)  # login page
        self.login_password.setFocus()
    def set_generate_password_dialog(self):
        self.generate_password_dialog = QDialog(self)
        dialog = self.generate_password_dialog
        dialog.setWindowTitle("Générer un mot de passe")
        dialog.setFixedSize(440, 470)

        layout = QVBoxLayout(dialog)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(10)

        title = QLabel("Générer un mot de passe")
        title.setObjectName("title")
        layout.addWidget(title)
        layout.addSpacing(4)

        length_label = QLabel("Longueur du mot de passe")
        length_label.setObjectName("fieldLabel")
        self.generate_length_input = QSpinBox()
        self.generate_length_input.setRange(
            MIN_PASSWORD_LENGTH,
            MAX_PASSWORD_LENGTH,
        )
        self.generate_length_input.setValue(DEFAULT_PASSWORD_LENGTH)

        layout.addWidget(length_label)
        layout.addWidget(self.generate_length_input)
        layout.addSpacing(4)

        characters_label = QLabel("Caractères à intégrer")
        characters_label.setObjectName("fieldLabel")
        layout.addWidget(characters_label)

        self.generate_lowercase_checkbox = QCheckBox("Minuscules (a-z)")
        self.generate_uppercase_checkbox = QCheckBox("Majuscules (A-Z)")
        self.generate_digits_checkbox = QCheckBox("Chiffres (0-9)")
        self.generate_symbols_checkbox = QCheckBox(
            "Caractères spéciaux (!@#$…)",
        )
        self._generator_checkboxes = (
            self.generate_lowercase_checkbox,
            self.generate_uppercase_checkbox,
            self.generate_digits_checkbox,
            self.generate_symbols_checkbox,
        )

        for checkbox in self._generator_checkboxes:
            checkbox.setChecked(True)
            layout.addWidget(checkbox)

        preview_label = QLabel("Aperçu")
        preview_label.setObjectName("fieldLabel")
        self.generate_preview_input = QLineEdit()
        self.generate_preview_input.setReadOnly(True)

        self.generate_preview_button = QPushButton("Régénérer")
        preview_layout = QHBoxLayout()
        preview_layout.addWidget(self.generate_preview_input)
        preview_layout.addWidget(self.generate_preview_button)

        self.generate_error_label = QLabel()
        self.generate_error_label.setObjectName("errorLabel")
        self.generate_error_label.setWordWrap(True)
        self.generate_error_label.hide()

        self.generate_apply_button = QPushButton("Utiliser ce mot de passe")
        self.generate_apply_button.setObjectName("unlockButton")
        self.generate_apply_button.setMinimumHeight(40)

        cancel_button = QPushButton("Annuler")
        cancel_button.clicked.connect(dialog.reject)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(cancel_button)
        buttons_layout.addWidget(self.generate_apply_button)

        layout.addSpacing(4)
        layout.addWidget(preview_label)
        layout.addLayout(preview_layout)
        layout.addWidget(self.generate_error_label)
        layout.addStretch()
        layout.addLayout(buttons_layout)

        self.generate_length_input.valueChanged.connect(
            self.update_generated_preview,
        )
        for checkbox in self._generator_checkboxes:
            checkbox.toggled.connect(self.update_generated_preview)
        self.generate_preview_button.clicked.connect(
            self.update_generated_preview,
        )
        self.generate_apply_button.clicked.connect(
            self.apply_generated_password,
        )

        self._generator_target_input: QLineEdit | None = None
        self._generator_on_applied = None

    def open_password_generator(
        self,
        target_input: QLineEdit | None = None,
        on_applied=None,
    ):
        self._generator_target_input = target_input
        self._generator_on_applied = on_applied

        # Sans champ cible, le mot de passe généré est copié dans le presse-papiers.
        self.generate_apply_button.setText(
            "Copier le mot de passe"
            if target_input is None
            else "Utiliser ce mot de passe",
        )

        self.update_generated_preview()
        self.generate_password_dialog.exec()

    def update_generated_preview(self, *_):
        # Le contrôleur est branché après la construction de la vue.
        if not hasattr(self, "controleur"):
            return

        try:
            password = self.controleur.generate_password(
                self.generate_length_input.value(),
                self.generate_lowercase_checkbox.isChecked(),
                self.generate_uppercase_checkbox.isChecked(),
                self.generate_digits_checkbox.isChecked(),
                self.generate_symbols_checkbox.isChecked(),
            )
        except ValueError as error:
            self.generate_preview_input.clear()
            self.generate_error_label.setText("Erreur : " + str(error))
            self.generate_error_label.show()
            self.generate_apply_button.setEnabled(False)
            return

        self.generate_preview_input.setText(password)
        self.generate_apply_button.setEnabled(True)
        self.generate_error_label.hide()

    def apply_generated_password(self):
        password = self.generate_preview_input.text()
        if not password:
            return

        if self._generator_target_input is None:
            # Ouvert depuis la page principale : on copie dans le presse-papiers.
            self.copy_temporarily(password)
        else:
            self._generator_target_input.setText(password)
            if self._generator_on_applied is not None:
                self._generator_on_applied()

        self.generate_password_dialog.accept()

    def ask_master_password(self):
        return self.login_password, self.login_error_label, self.login_button

    def ask_to_add_new_mdp(self):
        return self.ask_add_new_mdp_button

    def ask_logout(self):
        return self.logout_button

    def add_new_mdp(self):
        return (
            self.add_new_mdp_name_input,
            self.add_new_mdp_url_input,
            self.add_new_mdp_username_input,
            self.add_new_mdp_password_input,
            self.add_new_mdp_error_label,
            self.add_new_mdp_cancel_button,
            self.add_new_mdp_submit_button,
        )

    def ask_change_master_password(self):
        return (
            self.settings_button,
            self.old_master_password,
            self.changed_master_password,
            self.changed_master_password_confirmation,
            self.change_master_password_error_label,
            self.change_master_password_button,
        )

    def ask_new_master_password(self):
        return (
            self.new_password,
            self.new_password_confirmation,
            self.create_error_label,
            self.create_button,
        )

    def display(self, page_to_show: int):
        match page_to_show:
            case 0:  # login page
                self.pages.setCurrentWidget(self.login_page)
            case 1:  # main page
                self.pages.setCurrentWidget(self.main_page)
                self.refresh_passwords()
            case 2:
                self.display_add_new_pwd_sub_page()
            case 3:  # create master password page
                self.pages.setCurrentWidget(self.create_password_page)
