from PySide6.QtWidgets import QLabel, QLineEdit, QPushButton

from model import storage


class Controleur:
    def __init__(self, vue):
        self.vue = vue

    def connect_master_password(
        self,
        password: QLineEdit,
        error_label: QLabel,
        submit_button: QPushButton,
    ):
        def unlock():
            value = password.text()

            if not value:
                error_label.setText("Saisissez votre mot de passe.")
            elif storage.check_password(value):
                password.clear()
                # on_success()
            else:
                error_label.setText("Mot de passe incorrect.")
                password.clear()

        submit_button.clicked.connect(unlock)
        password.returnPressed.connect(unlock)
