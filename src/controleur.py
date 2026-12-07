from PySide6.QtWidgets import QLabel, QLineEdit, QPushButton

from model.storage import PasswordEntry


class Controleur:
    password: str | None = None

    def __init__(self, modele, vue):
        self.modele = modele
        self.vue = vue

    def connect_master_password(
        self,
        login_password: QLineEdit,
        login_error_label: QLabel,
        login_button: QPushButton,
    ):
        def unlock():
            value = login_password.text()

            if not value:
                login_error_label.setText(
                    "Erreur : veuillez saisir votre mot de passe.",
                )
                login_error_label.show()
            elif self.modele.storage.check_password(value):
                login_password.clear()
                self.password = value
                self.vue.display(1)  # main page
                self.vue.start_auto_lock()
            else:
                login_error_label.setText("Erreur : mot de passe incorrect.")
                login_error_label.show()
                login_password.clear()

        login_button.clicked.connect(unlock)
        login_password.returnPressed.connect(unlock)

    def ask_add_new_password(self, ask_add_new_pwd_button: QPushButton):
        def ask_add_new_pwd():
            self.vue.display(2)

        ask_add_new_pwd_button.clicked.connect(ask_add_new_pwd)

    def add_new_password(
        self,
        login_password,
        add_new_mdp_name_input,
        add_new_mdp_url_input,
        add_new_mdp_username_input,
        add_new_mdp_password_input,
        add_new_mdp_error_label,
        add_new_mdp_cancel_button,
        add_new_mdp_submit_button,
    ):
        add_new_mdp_submit_button.clicked.connect(
            lambda: (
                self.modele.actions.add_password(
                    self.password,
                    add_new_mdp_name_input.text(),
                    add_new_mdp_url_input.text(),
                    add_new_mdp_username_input.text(),
                    add_new_mdp_password_input.text(),
                ),
                self.vue.refresh_passwords(),
            ),
        )

    def get_passwords(self) -> list[PasswordEntry]:
        return self.modele.storage.load(self.password)

    def generate_password(
        self,
        length: int,
        use_lowercase: bool,
        use_uppercase: bool,
        use_digits: bool,
        use_symbols: bool,
    ) -> str:
        return self.modele.generator.generate_password(
            length,
            use_lowercase=use_lowercase,
            use_uppercase=use_uppercase,
            use_digits=use_digits,
            use_symbols=use_symbols,
        )

    def edit_password(self, old_entry: PasswordEntry, name: str, site: str, username: str, password: str):
        self.modele.actions.edit_password(self.password, old_entry, name, site, username, password)

    def delete_password(self, entry: PasswordEntry):
        self.modele.actions.delete_password(self.password, entry)

    def import_passwords(self, path: str):
        self.modele.actions.import_json(self.password, path)

    def logout(self):
        """Verrouille le coffre-fort (déconnexion manuelle ou automatique)."""
        self.password = None
        self.vue.lock()

    def connect_logout(self, logout_button: QPushButton):
        logout_button.clicked.connect(self.logout)

    def get_auto_lock_settings(self) -> tuple[bool, int]:
        return self.modele.settings.load_auto_lock()

    def set_auto_lock_settings(self, enabled: bool, minutes: int):
        self.modele.settings.save_auto_lock(enabled, minutes)

    def show_first_page(self):
        if self.modele.storage.has_password():
            self.vue.display(0)  # login page
        else:
            self.vue.display(3)  # create master password page

    def connect_create_master_password(
        self,
        password: QLineEdit,
        confirmation: QLineEdit,
        error_label: QLabel,
        submit_button: QPushButton,
    ):
        def create():
            try:
                self.modele.actions.create_master_password(
                    password.text(),
                    confirmation.text(),
                )
                error_label.clear()
                self.vue.display(0)  # login page
            except ValueError as error:
                error_label.setText("Erreur : " + str(error))

            password.clear()
            confirmation.clear()

        submit_button.clicked.connect(create)
        confirmation.returnPressed.connect(create)

    def connect_change_master_password(
        self,
        settings_button: QPushButton,
        old_password: QLineEdit,
        new_password: QLineEdit,
        confirmation: QLineEdit,
        error_label: QLabel,
        submit_button: QPushButton,
    ):
        def change():
            try:
                self.modele.actions.change_master_password(
                    old_password.text(),
                    new_password.text(),
                    confirmation.text(),
                )
            except ValueError as error:
                error_label.setText("Erreur : " + str(error))
                error_label.show()
                return

            # On garde le nouveau mot de passe, sinon la liste ne peut plus être déchiffrée
            self.password = new_password.text()
            self.vue.change_master_password_dialog.accept()

        settings_button.clicked.connect(self.vue.show_change_master_password_dialog)
        submit_button.clicked.connect(change)
        confirmation.returnPressed.connect(change)
