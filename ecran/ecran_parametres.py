import tkinter as tk
from tkinter import ttk
import pygame
from theme import Theme
from librairie.graphique.graphique_interface import GraphiqueInterface
from enums.ecran_etat_enum import EcranEtat
from ecran.ecran import Ecran
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
from element.gestionnaire_commentaires import GestionnaireCommentaire

"""langues = {
    'fr': {
        'Réglages_du_son': "Réglages du son",
        'Réglages_du_thème': "Réglages du thème",
        'Langue': "Langue"
    },
    'en': {
        'Réglages_du_son': "Sound Settings",
        'Réglages_du_thème': "Theme Settings",
        'Langue': "Language"
    }
}"""

"""class SoundSettings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.volume = 50  # Valeur du volume par défaut
        return cls._instance

    def set_volume(self, volume):
        self.volume = volume

    def get_volume(self):
        return self.volume"""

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
        #self.update_interface()  # Initialiser l'interface avec la langue actuelle

        # Charger le son avec pygame
        #self.audio_file_path = "son/music.mp3"
        #self.play_sound_background(self.audio_file_path)

    """def update_interface(self):
        # Obtention des textes de l'interface selon la langue
        texts = langues[self.langue]

        # Mise à jour du texte des boutons
        self.btn_sound['text'] = texts['Réglages_du_son']
        self.btn_theme['text'] = texts['Réglages_du_thème']
        self.btn_language['text'] = texts['Langue']"""

    def open_langue(self):
        pass
        """langue_window = tk.Toplevel(self)
        langue_window.geometry("200x150")
        langue_window.title("Langue")

        label_langue = tk.Label(langue_window, text="Choisir la langue:", font=("Verdana", 10))
        label_langue.pack(pady=5)

        # Options de langue disponibles
        langue_options = ttk.Combobox(langue_window, values=list(langues.keys()))
        langue_options.pack(pady=5)
        langue_options.set(self.langue)  # Langue actuelle sélectionnée par défaut"""

        """def changer_langue():
            selected_langue = langue_options.get()
            if selected_langue in langues:
                self.langue = selected_langue
                self.update_interface()  # Mettre à jour l'interface avec la nouvelle langue
                langue_window.destroy()  # Fermer la fenêtre de sélection de langue
            else:
                print("Langue non disponible")
            self.update_interface()


        button_apply_langue = ttk.Button(langue_window, text="Appliquer", command=changer_langue)
        button_apply_langue.pack(pady=10)"""


    def open_theme(self):
        pass
        #theme_window = Theme()

    def open_sound_settings(self):
        pass
        """sound_window = tk.Toplevel(self)
        sound_window.geometry("300x200")
        sound_window.title("Réglages du son")

        label_sound = tk.Label(sound_window, text="Réglages du son", font=("Verdana", 12, "bold"))
        label_sound.pack(pady=10)

        self.scale_volume = ttk.Scale(sound_window, from_=0, to=100, length=200, orient="horizontal")
        self.scale_volume.set(self.sound_settings.get_volume())
        self.scale_volume.pack(pady=5)
        self.scale_volume.bind("<ButtonRelease-1>", self.change_volume)

        button_apply = ttk.Button(sound_window, text="Appliquer", command=sound_window.destroy)
        button_apply.pack(pady=10)"""

    """def play_sound_background(self, audio_file):
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load(audio_file)
        pygame.mixer.music.play(-1)

    def change_volume(self, event):
        volume = self.scale_volume.get()
        pygame.mixer.music.set_volume(volume / 100)

if __name__ == "__main__":
    sound_settings = SoundSettings()
    app = Parametres(sound_settings)
    app.mainloop()"""
    
    def afficher(self):
        self.graphic.ouvrir_fenetre(self.fenetre_menu)