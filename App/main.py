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

    vue.show()

    #boucle événementielle
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
