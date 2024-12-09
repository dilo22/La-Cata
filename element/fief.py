import tkinter as tk
from element.construction import ElementBuilder
from ecran.ecran_village import Village
import random
class Fief:
    def __init__(self, canvas, on_village_click):
        self.canvas = canvas
        self.builder = ElementBuilder(canvas)
        self.on_village_click = on_village_click  # Callback pour signaler un clic sur un village
        self.village_positions = [(850, 180), (140, 140), (500, 400), (1150, 450)]
        self.tree_positions = [(230, 150), (250, 250), (1050, 150), (750, 150), (500, 250), (1050, 450), (200, 500), (750, 550), (1000, 400)]
        self.mountain_positions = [(180, 50), (220, 50), (260, 50), (300, 50), (1250, 550), (650, 500), (300, 550)]

        self.villages_accessibles = {i: False for i in range(len(self.village_positions))}
        self.villages_accessibles[0] = True  # Le premier village est accessible par défaut
        self.villages_ouverts = {}  # Dictionnaire pour les villages ouverts
        self.village_ids = {}  # ID des villages pour le canvas

        self.en_mode_achat = False  # Indique si le joueur est en mode "Sélection d'achat"
        # Créer le fief
        self.create_fief()
        
    def create_fief(self):
        """Crée les éléments du fief."""
        self.builder.create_field()
        self.builder.create_sine_wave_river(0, 200, 30, 70, 0.009, "horizontal")
        self.builder.create_sine_wave_river(900, 265, 30, 70, 0.02, "vertical")
        self.builder.add_multiple_trees(self.tree_positions)
        self.builder.add_multiple_mountains(self.mountain_positions)
        self.create_villages()

    def create_villages(self):
        """Crée les villages sur le canvas."""
        for i, position in enumerate(self.village_positions):
            village_id = self.builder.create_castle_village(position[0], position[1], accessible=self.villages_accessibles[i])
            self.village_ids[i] = village_id

            # Si le village est accessible, rendre interactif
            if self.villages_accessibles[i]:
                self.make_village_interactive(village_id, i)
            else:
                self.canvas.tag_bind(village_id, "<Enter>", lambda e: self.canvas.config(cursor="no"))

    def make_village_interactive(self, village_id, village_index):
        """Rend un village interactif."""
        self.canvas.tag_bind(village_id, "<Enter>", lambda e: self.on_village_hover(e, enter=True))
        self.canvas.tag_bind(village_id, "<Leave>", lambda e: self.on_village_hover(e, enter=False))
        self.canvas.tag_bind(village_id, "<ButtonPress-1>", lambda e: self.on_village_click(village_index))

    def on_village_hover(self, event, enter):
        """Change le curseur lors du survol d'un village."""
        cursor_style = "hand2" if enter else ""
        self.canvas.config(cursor=cursor_style)

    def acheter_village(self, village_index):
        """Débloque un village pour l'achat."""
        if village_index in self.villages_accessibles and not self.villages_accessibles[village_index]:
            self.villages_accessibles[village_index] = True  # Marquer le village comme accessible
            village_id = self.village_ids[village_index]
            self.canvas.itemconfig(village_id, fill="grey")  # Changer la couleur pour signaler l'accessibilité
            self.make_village_interactive(village_id, village_index)  # Rendre le village interactif

    def fermer_village(self, village_index):
        """Ferme un village ouvert."""
        if village_index in self.villages_ouverts:
            self.villages_ouverts[village_index].fermer_village()
            del self.villages_ouverts[village_index]

