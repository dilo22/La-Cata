from librairie.graphique.graphique_interface import GraphiqueInterface
from ecran.ecran import Ecran
import tkinter as tk
from enums.ecran_etat_enum import EcranEtat
from PIL import Image, ImageTk
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
import os

class EcranProgress(Ecran):
    def __init__(self, graphique: GraphiqueInterface, vue_manager_etat: GestionnaireEtatEcran):
        super().__init__()
        self.gestionnaire_etat_ecran = vue_manager_etat
        self.graphique = graphique
        self.fenetre_progress = None
        self.progress_bar = None
        self.label = None
        self.background_image = None
        self.progress_completed = False  # État pour vérifier si la progression est terminée

    def initialiser_interface(self):
        self.fenetre_progress = self.graphique.creer_fenetre("Chargement", 700, 700)

        # Frame principale pour les éléments
        root_frame = self.graphique.creer_frame(self.fenetre_progress, bg="#93cb83")

        # Redimensionner l'image avant de l'afficher
        #image_originale = Image.open("images/ph.jpg")
        #image_redimensionnee = image_originale.resize((600, 600), Image.LANCZOS)
        #self.background_image = ImageTk.PhotoImage(image_redimensionnee, master=self.fenetre_progress)
        # Vérification de l'image avant de la charger

        image_path = "images/ph.jpg"
        if os.path.exists(image_path):
            image_originale = Image.open(image_path)
            image_redimensionnee = image_originale.resize((600, 600), Image.LANCZOS)
            self.background_image = ImageTk.PhotoImage(image_redimensionnee, master=self.fenetre_progress)
        else:
            print(f"⚠️ Image {image_path} introuvable, arrière-plan désactivé.")
            self.background_image = None

        # Ajouter l'image seulement si elle existe
        if self.background_image:
            bg_image = self.graphique.creer_widget(root_frame, image=self.background_image)
            bg_image.image = self.background_image  # Conserver une référence de l'image
            bg_image.pack(side="top")
        else:
            print("Aucune image de fond, affichage du fond désactivé.")
        root_frame.place(relx=0.5, rely=1, anchor="s")
        
        # Création d'une barre de progression déterminée
        self.progress_bar = self.graphique.creer_progress_bar(root_frame, orient="horizontal", length=500,
                                                              mode="determinate")
        self.progress_bar.pack(side="bottom", padx=500, pady=20)

        # Création d'une étiquette pour afficher le message
        self.label = self.graphique.creer_widget(root_frame, text="Préparez-vous!", bg="#93cb83",
                                                 font=("Verdana", 14))
        self.label.pack(pady=10)

        # Lancement de la progression
        self.fenetre_progress.after(99, self.check_progress)

        # Lier l'événement de touche pour fermer la fenêtre après la progression
        self.fenetre_progress.bind("<Key>", self.on_key_pressed)

    def check_progress(self):
        if self.progress_bar['value'] >= 98:
            self.progress_bar.stop()
            self.progress_completed = True
            self.label.config(text="APPUYER SUR UNE TOUCHE POUR CONTINUER", font=("Verdana", 10))
        else:
            self.progress_bar.step(1)
            self.fenetre_progress.after(60, self.check_progress)

    def on_key_pressed(self, event):
        """Ferme la fenêtre de progression si la barre est terminée et affiche le jeu."""
        if self.progress_completed:
            self.graphique.fermer_fenetre(self.fenetre_progress)
            #self.callback_fin_progression()  # Appeler la fonction de rappel pour lancer EcranJeu
            self.gestionnaire_etat_ecran.set_etat(EcranEtat.JEU)
            self.gestionnaire_etat_ecran.afficher_etat()

    def afficher(self):
        self.graphique.ouvrir_fenetre(self.fenetre_progress)