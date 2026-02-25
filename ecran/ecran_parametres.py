from librairie.graphique.graphique_interface import GraphiqueInterface
from ecran.ecran import Ecran
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran


class Parametres(Ecran):
    def __init__(self, graphic: GraphiqueInterface, vue_manager_etat: GestionnaireEtatEcran):
        super().__init__()
        self.graphic = graphic
        self.vue_manager_etat = vue_manager_etat
        self.graphique = graphic
        self.fenetre_menu = None

    def initialiser_interface(self):

        self.fenetre_menu = self.graphic.creer_fenetre("Paramètres du jeu", 600, 500)
        #self.langue = langue  # Stockage de la langue actuelle
        #self.sound_settings = sound_settings
        self.root_frame = self.graphique.creer_frame(self.fenetre_menu, bg="#60a2c4")
        self.root_frame.pack(fill='both', expand=True)
        # Création des boutons
        self.bouton_son = self.graphique.creer_button(frame=self.root_frame, fonction=self.ouvrir_son,
                                                    bg="#492f9d", activebackground="#2a1177", label="Réglages du son",
                                                    font=("Verdana", 14), width=30, height=3)
        self.bouton_son.pack(padx=40, pady=2, expand=True)

        self.bouton_theme = self.graphique.creer_button(frame=self.root_frame, fonction=self.ouvrir_theme,
                                                    bg="#492f9d", activebackground="#2a1177", label="Réglages du thème",
                                                    font=("Verdana", 14), width=30, height=3 )
        self.bouton_theme.pack(padx=40, pady=2, expand=True)

        self.bouton_language = self.graphique.creer_button(frame=self.root_frame, fonction=self.ouvrir_langue,
                                                    bg="#492f9d", activebackground="#2a1177", label="Langue",
                                                    font=("Verdana", 14), width=30, height=3)

        self.bouton_language.pack(padx=40, pady=2, expand=True)
 

    def ouvrir_langue(self):
        pass
       


    def ouvrir_theme(self):
        pass
        

    def ouvrir_son(self):
        pass


    
    def afficher(self):
        self.graphic.ouvrir_fenetre(self.fenetre_menu)