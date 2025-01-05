
class GestionnaireActions:
    def __init__(self, gestionnaire_etat, ecran_jeu):
        self.gestionnaire_etat = gestionnaire_etat
        self.ecran_jeu = ecran_jeu
        self.action_effectuee = False

    def capturer_action(self, action, contexte):
        """
        Capture une action effectuée.
        """
       
        print(f"Action capturée : {action} dans le contexte {contexte}")
        self.ecran_jeu.afficher_notification(f"Action capturée : {action} dans le contexte {contexte}")
        self.ecran_jeu.action_effectuee = True
        self.ecran_jeu.gestionnaire_villages.rafraichir_donnees_globales()
        self.ecran_jeu.fin_tour()  # Appel correct de la méthode fin_tour


        """print(f"Action capturée : {action} dans le contexte {contexte}")
        self.ecran_jeu.afficher_notification(f"Action capturée : {action} dans le contexte {contexte}")
        self.ecran_jeu.action_effectuee = True
        self.ecran_jeu.fin_tour()

        #self.ecran_jeu.action_effectuee = True
        #self.action_effectuee = True  # Marque l'action comme effectuée
        self.ecran_jeu.gestionnaire_villages.rafraichir_donnees_globales()
        #self.ecran_jeu.fin_tour()  # Passe explicitement au tour suivant"""

    