import tkinter as tk
from tkinter import ttk
import pygame
from librairie.graphique.graphique_interface import GraphiqueInterface
from enums.ecran_etat_enum import EcranEtat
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

        self.fenetre_menu = self.graphic.creer_fenetre("Paramètres du jeu", 600, 500, "images/icone.ico")
        #self.langue = langue  # Stockage de la langue actuelle
        #self.sound_settings = sound_settings
        self.root_frame = self.graphique.creer_frame(self.fenetre_menu, bg="#60a2c4")
        self.root_frame.pack(fill='both', expand=True)
        # Création des boutons
        self.btn_sound = self.graphique.creer_button(frame=self.root_frame, fonction=self.open_sound_settings,
                                                    bg="#492f9d", activebackground="#2a1177", label="Réglages du son",
                                                    font=("Verdana", 14), width=30, height=3)
        self.btn_sound.pack(padx=40, pady=2, expand=True)

        self.btn_theme = self.graphique.creer_button(frame=self.root_frame, fonction=self.open_theme,
                                                    bg="#492f9d", activebackground="#2a1177", label="Réglages du thème",
                                                    font=("Verdana", 14), width=30, height=3 )
        self.btn_theme.pack(padx=40, pady=2, expand=True)

        self.btn_language = self.graphique.creer_button(frame=self.root_frame, fonction=self.open_langue,
                                                    bg="#492f9d", activebackground="#2a1177", label="Langue",
                                                    font=("Verdana", 14), width=30, height=3)

        self.btn_language.pack(padx=40, pady=2, expand=True)
 

    def open_langue(self):
        pass
       


    def open_theme(self):
        pass
        

    def open_sound_settings(self):
        pass


    
    def afficher(self):
        self.graphic.ouvrir_fenetre(self.fenetre_menu)