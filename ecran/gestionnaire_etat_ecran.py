from enums.ecran_etat_enum import EcranEtat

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
        vue = self.ecrans.get(self.get_etat())
        if vue:
            # Cacher toutes les fenêtres actives
            for ecran in self.ecrans.values():
                if hasattr(ecran, "fenetre") and ecran.fenetre and ecran.fenetre.winfo_exists():
                    ecran.fenetre.withdraw()
            # Afficher l'écran actuel
            vue.initialiser_interface()
            vue.afficher()
