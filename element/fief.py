import tkinter as tk
from element.construction import ElementBuilder  # Assurez-vous que ce chemin est correct
from element.ressources1 import Ressources1  # Classe Ressources pour gérer les moyennes de chaque village

class Fief:
    def __init__(self, canvas, on_village_click):
        self.canvas = canvas
        self.builder = ElementBuilder(canvas)  # Instancier ElementBuilder pour créer des éléments
        self.on_village_click = on_village_click  # Callback pour signaler un clic sur un village
        self.village_positions = [(850, 180), (140, 140), (500, 400), (1150, 450)]
        self.tree_positions = [(230, 150), (250, 250), (1050, 150), (750, 150), (500, 250), (1050, 450), (200, 500), (750, 550), (1000, 400)]
        self.mountain_positions = [(180, 50), (220, 50), (260, 50), (300, 50), (1250, 550), (650, 500), (300, 550)]

        self.villages_etat = {i: False for i in range(len(self.village_positions))}
        self.villages_etat[0] = True  # Le premier village est accessible par défaut
        self.village_ids = {}
        self.villages = {}  # Dictionnaire pour stocker les ressources de chaque village

        # Créer les éléments du fief
        self.create_fief()

    def create_fief(self):
        self.builder.create_field()
        self.create_villages()
        self.builder.create_sine_wave_river(0, 200, 30, 70, 0.009, "horizontal")
        self.builder.create_sine_wave_river(900, 265, 30, 70, 0.02, "vertical")
        self.builder.add_multiple_trees(self.tree_positions)
        self.builder.add_multiple_mountains(self.mountain_positions)

    def create_villages(self):
        for i, position in enumerate(self.village_positions):
            village_id = self.builder.create_castle_village(position[0], position[1], accessible=self.villages_etat[i])
            self.village_ids[i] = village_id
            self.villages[i] = Ressources1()  # Créer une instance de Ressources pour chaque village
            if self.villages_etat[i]:
                self.make_village_interactive(village_id, i)
            else:
                self.canvas.tag_bind(village_id, "<Enter>", lambda e: self.canvas.config(cursor="no"))

    def make_village_interactive(self, village_id, village_index):
        self.canvas.tag_bind(village_id, "<Enter>", lambda e: self.on_village_hover(e, enter=True))
        self.canvas.tag_bind(village_id, "<Leave>", lambda e: self.on_village_hover(e, enter=False))
        self.canvas.tag_bind(village_id, "<ButtonPress-1>", lambda e: self.on_village_click(village_index))

    def on_village_hover(self, event, enter):
        cursor_style = "hand2" if enter else ""
        self.canvas.config(cursor=cursor_style)

    def acheter_village(self, village_index):
        if village_index in self.villages_etat and not self.villages_etat[village_index]:
            self.villages_etat[village_index] = True
            village_id = self.village_ids[village_index]
            self.canvas.itemconfig(village_id, fill="gray")
            self.make_village_interactive(village_id, village_index)

    def calculer_moyennes_fief(self):
        total_ressources = total_argent = total_humeur = total_habitants = 0
        for village in self.villages.values():
            stats = village.obtenir_statistiques()
            total_ressources += stats["Moyenne Ressources"] * stats["Nombre Habitants"]
            total_argent += stats["Moyenne Argent"] * stats["Nombre Habitants"]
            total_humeur += stats["Moyenne Humeur"] * stats["Nombre Habitants"]
            total_habitants += stats["Nombre Habitants"]

        if total_habitants > 0:
            moyenne_ressources = total_ressources / total_habitants
            moyenne_argent = total_argent / total_habitants
            moyenne_humeur = total_humeur / total_habitants
        else:
            moyenne_ressources = moyenne_argent = moyenne_humeur = 0

        # Affichage des moyennes dans l'interface du fief
        return {
            "Moyenne Ressources": moyenne_ressources,
            "Moyenne Argent": moyenne_argent,
            "Moyenne Humeur": moyenne_humeur,
            "Nombre Total Habitants": total_habitants
        }

    def afficher_statistiques_fief(self):
        stats = self.calculer_moyennes_fief()
        # Affichage des stats dans le cadre en haut du fief
        # Exemple : print(stats) ou afficher dans un Label
