import tkinter as tk
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
from librairie.graphique.graphique_interface import GraphiqueInterface
from ecran.ecran import Ecran
from ecran.ecran_progress import EcranProgress
from element.fief import Fief
from element.ressources import Ressources
from element.action import Action
from ecran.ecran_village import Village  
from element.ressources1 import Ressources1

class EcranJeu(Ecran):
    def __init__(self, graphique: GraphiqueInterface, view_manager_etat: GestionnaireEtatEcran):
        super().__init__()
        self.graphique = graphique
        self.view_manager_etat = view_manager_etat
        self.fenetre_jeu = None
        self.canvas = None
        self.image_action = None  
        self.fief = None
        self.stats_label = None  # Label pour afficher les statistiques

    def initialiser_interface(self):
        # Crée la fenêtre principale et configure Tkinter
        self.fenetre_jeu = self.graphique.creer_fenetre("La Cata", 1400, 750, "images/icone.ico")
        
        frame_principale = self.graphique.creer_frame(self.fenetre_jeu, bg="green", width=1370, height=790)
        frame_principale.pack(fill="both", expand=True)
        image_path = "images/acheter_village.png"
        image_width = 50
        image_height = 50
        self.image_action = self.graphique._creer_image(image_path, image_width, image_height, master=self.fenetre_jeu)

        # Section des ressources
        frame_ressources = self.graphique.creer_frame(frame_principale, bg="green", height=500)
        frame_ressources.pack(side="top", padx=10, pady=10)
        self.stats_label = tk.Label(frame_ressources, text="", bg="green", fg="white", font=("Arial", 12))
        self.stats_label.pack()  # Affiche les statistiques dans un label

        frame_fief = self.graphique.creer_frame(frame_principale, bg="skyblue")
        frame_fief.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(frame_fief, width=1400, height=500, bg="lightgreen")
        self.canvas.pack(fill="both", expand=True)

        # Créez une instance de Fief en passant la méthode on_village_click
        self.fief = Fief(self.canvas, on_village_click=self.ouvrir_village)

        frame_actions = self.graphique.creer_frame(frame_principale, bg="green", height=100)
        frame_actions.pack(side="bottom", fill="x")

        # Créer le bouton d'action avec l'image
        self.creer_bouton_action(frame_actions)
        
        # Mettre à jour et afficher les statistiques du fief
        self.afficher_stats_fief()

    def creer_bouton_action(self, parent_frame):
        if self.image_action:
            bouton_action_1 = tk.Button(parent_frame, image=self.image_action, command=self.action_1)
            bouton_action_1.image = self.image_action
        else:
            bouton_action_1 = tk.Button(parent_frame, text="Action 1", command=self.action_1)
        bouton_action_1.pack(side="right", padx=10, pady=10)

    def action_1(self):
        pass  # Logique pour action 1

    def ouvrir_village(self, village_index):
        # Cette méthode ouvre la fenêtre du village
        Village(self.canvas, village_name=f"Village {village_index + 1}")

    def afficher_stats_fief(self):
        # Récupère les statistiques de ressources du fief
        stats = self.fief.calculer_moyennes_fief()
        # Formatage des statistiques pour l'affichage
        stats_text = (
            f"Moyenne des ressources : {stats['Moyenne Ressources']:.2f}\n"
            f"Moyenne de l'argent : {stats['Moyenne Argent']:.2f}\n"
            f"Moyenne de l'humeur : {stats['Moyenne Humeur']:.2f}\n"
            f"Nombre total d'habitants : {stats['Nombre Total Habitants']}"
        )
        # Mise à jour du texte dans le label
        self.stats_label.config(text=stats_text)

    def afficher(self):
        self.graphique.ouvrir_fenetre(self.fenetre_jeu)
