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
                error_label.setText("Erreur : veuillez saisir votre mot de passe.")
                error_label.show()
            elif self.modele.storage.check_password(value):
                password.clear()
                self.vue.display(1) #main page
            else:
                error_label.setText("Erreur : mot de passe incorrect.")
                error_label.show()
                password.clear()

        submit_button.clicked.connect(unlock)
        password.returnPressed.connect(unlock)

    def show_first_page(self):
        if self.modele.storage.has_password():
            self.vue.display(0) #login page
        else:
            self.vue.display(2) #create master password page

    def connect_create_master_password(
        self,
        password: QLineEdit,
        confirmation: QLineEdit,
        error_label: QLabel,
        submit_button: QPushButton,
    ):
        def create():
            try:
                self.modele.actions.create_master_password(password.text(), confirmation.text())
                error_label.clear()
                self.vue.display(0) #login page
            except ValueError as error:
                error_label.setText("Erreur : " + str(error))

            password.clear()
            confirmation.clear()

        submit_button.clicked.connect(create)
        confirmation.returnPressed.connect(create)
