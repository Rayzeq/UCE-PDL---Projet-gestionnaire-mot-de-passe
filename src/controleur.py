from PySide6.QtWidgets import QLabel, QLineEdit, QPushButton


class Controleur:
    def __init__(self, modele, vue):
        self.modele = modele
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
            elif self.modele.storage.check_password(value):
                password.clear()
                self.vue.display(1) #main page
            else:
                error_label.setText("Mot de passe incorrect.")
                password.clear()

        submit_button.clicked.connect(unlock)
        password.returnPressed.connect(unlock)
