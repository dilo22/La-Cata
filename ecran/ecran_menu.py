import tkinter as tk
from librairie.graphique.graphique_interface import GraphiqueInterface
from enums.ecran_etat_enum import EcranEtat
from ecran.ecran import Ecran
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
import os

class EcranMenu(Ecran):
    def __init__(self, graphic: GraphiqueInterface, vue_manager_etat: GestionnaireEtatEcran):
        super().__init__()
        # Initialisation de la fenêtre principale si GraphiqueInterface ne le fait pas
        self.fenetre_menu = graphic.creer_fenetre("Menu Principal", 800, 700)
        self.gestionnaire_etat_ecran = vue_manager_etat
        self.graphique = graphic
        self.logo_image = None  # Initialisation différée pour éviter les conflits

    def initialiser_interface(self):
        # Initialiser root_frame et top_frame
        self.root_frame = self.graphique.creer_frame(self.fenetre_menu, bg="#60a2c4")
        self.root_frame.pack(fill='both', expand=True)
        self.top_frame = self.graphique.creer_frame(self.root_frame, bg="#60a2c4")
        self.top_frame.pack(side="top", pady=10)

        # Charger l'image après un délai pour garantir l'initialisation
        self.fenetre_menu.after(100, self.afficher_logo)

        # Création de la frame pour les boutons
        self.frame = tk.Frame(self.root_frame, bg="#60a2c4")
        self.frame.pack(side="top", pady=0)

        # Boutons du menu principal
        self.bouton_1 = self.graphique.creer_button(frame=self.root_frame, fonction=self.ouvrir_jeu, bg="#492f9d", activebackground="#2a1177", label="Lancer Partie", font=("Verdana", 14), width=30, height=3)
        self.bouton_1.pack(padx=40, pady=2, expand=True)

        self.bouton_2 = self.graphique.creer_button(frame=self.root_frame, fonction=self.ouvrir_parametres, bg="#492f9d", activebackground="#2a1177", label="Paramètres", font=("Verdana", 14), width=30, height=3)
        self.bouton_2.pack(padx=40, pady=2, expand=True)

        self.bouton_3 = self.graphique.creer_button(frame=self.root_frame, fonction=self.ouvrir_regle, bg="#492f9d", activebackground="#2a1177", label="Règles", font=("Verdana", 14), width=30, height=3)
        self.bouton_3.pack(padx=40, pady=2, expand=True)

        self.bouton_4 = self.graphique.creer_button(frame=self.root_frame, fonction=exit, bg="#492f9d", activebackground="#2a1177", label="Quitter le jeu", font=("Verdana", 14), width=30, height=3)
        self.bouton_4.pack(padx=40, pady=2, expand=True)

    def afficher_logo(self):
        logo_path = "images/logo.png"
        if os.path.exists(logo_path):
            self.logo_image = tk.PhotoImage(file=logo_path)
            self.logo_label = tk.Label(self.top_frame, image=self.logo_image, bg="#60a2c4")
            self.logo_label.image = self.logo_image
            self.logo_label.pack(fill="both", expand=True, anchor="center", padx=5)
        else:
            print(f"⚠️ Image {logo_path} introuvable, affichage du logo désactivé.")

    def ouvrir_jeu(self):
        if hasattr(self, "fenetre_menu") and self.fenetre_menu:
            self.graphique.fermer_fenetre(self.fenetre_menu)
        
        self.gestionnaire_etat_ecran.set_etat(EcranEtat.PROGRESS)
        self.gestionnaire_etat_ecran.afficher_etat()

    def ouvrir_regle(self):
      
        self.gestionnaire_etat_ecran.set_etat(EcranEtat.REGLE_JEU)
        self.gestionnaire_etat_ecran.afficher_etat()

    def ouvrir_parametres(self):
        self.gestionnaire_etat_ecran.set_etat(EcranEtat.PARAMETRES)
        self.gestionnaire_etat_ecran.afficher_etat()

    def afficher(self):
        self.graphique.ouvrir_fenetre(self.fenetre_menu)
