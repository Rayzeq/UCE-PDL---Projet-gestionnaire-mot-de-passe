import sys

from PySide6.QtWidgets import QApplication

from modele import Modele
from vue import Vue
from controleur import Controleur


def main():
    app = QApplication(sys.argv)

    modele = Modele()
    vue = Vue()
    controleur = Controleur(modele, vue)

    password, error_label, submit_button = vue.ask_master_password_page()
    controleur.connect_master_password(password, error_label, submit_button)

    vue.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
