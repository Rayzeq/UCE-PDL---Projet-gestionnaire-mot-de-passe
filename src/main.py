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
    vue.controleur = controleur

    login_password, login_error_label, login_button = vue.ask_master_password()
    controleur.connect_master_password(login_password, login_error_label, login_button)
    controleur.connect_create_master_password(*vue.ask_new_master_password())
    controleur.connect_change_master_password(*vue.ask_change_master_password())
    controleur.connect_logout(vue.ask_logout())

    controleur.ask_add_new_password(vue.ask_to_add_new_mdp())

    add_new_mdp_name_input, add_new_mdp_url_input, add_new_mdp_username_input, add_new_mdp_password_input, add_new_mdp_error_label, add_new_mdp_cancel_button, add_new_mdp_submit_button = vue.add_new_mdp()
    controleur.add_new_password(login_password, add_new_mdp_name_input, add_new_mdp_url_input, add_new_mdp_username_input, add_new_mdp_password_input, add_new_mdp_error_label, add_new_mdp_cancel_button, add_new_mdp_submit_button)

    controleur.show_first_page()

    vue.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
