from enums.ecran_etat_enum import EcranEtat
import tkinter as tk

class GestionnaireEtatEcran:
    def __init__(self):
        self.etat: EcranEtat = EcranEtat.MENU  # Initialiser avec l'état MENU
        self.ecrans = {}

    def ajouter_ecran(self, etat, ecran):
        """Ajoute un écran au gestionnaire."""
        self.ecrans[etat] = ecran

    def get_etat(self):
        """Retourne l'état actuel."""
        return self.etat

    def set_etat(self, etat: EcranEtat):
        """Change l'état actuel."""
        self.etat = etat

    def afficher_etat(self):
        """Affiche l'état actuel en utilisant l'écran associé."""
        etat_actuel = self.get_etat()
        vue = self.ecrans.get(etat_actuel)

        if vue is None:
            print(f"Problème : Aucun écran trouvé pour l'état {etat_actuel}. Réinitialisation vers MENU...")
            self.set_etat(EcranEtat.MENU)
            vue = self.ecrans.get(EcranEtat.MENU)

        if vue:
            print(f"Affichage de l'écran : {etat_actuel}")
            vue.initialiser_interface()
            vue.afficher()
        else:
            print("Impossible d'afficher un écran même après réinitialisation.")

