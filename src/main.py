import sys

from PySide6.QtWidgets import QApplication

from controleur import Controleur
from vue import Vue
from modele import Modele


def main():
    app = QApplication(sys.argv)

    modele = Modele()
    vue = Vue()
    controleur = Controleur(modele, vue)

    password, error_label, submit_button = vue.ask_master_password()
    controleur.connect_master_password(password, error_label, submit_button)

    vue.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
