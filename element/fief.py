import random
import math
from shapely.geometry import Polygon
from element.construction import ElementBuilder
import tkinter as tk
from element.zones_interdites import is_in_forbidden_area
from shapely.geometry import Point

class Fief:
    def __init__(self, canvas, on_village_click=None):
        self.canvas = canvas
        self.on_village_click = on_village_click
        self.joueurs = []  # Liste des nobles participant au jeu
        # Initialisation de l'ElementBuilder
        self.builder = ElementBuilder(canvas)
      
        # Dimensions du canvas
        self.canvas_width = int(self.canvas['width'])
        self.canvas_height = int(self.canvas['height'])
        self.en_mode_achat = False
        # Initialisation des marges
        self.margin_top = 50
        self.margin_bottom = 50
        self.margin_left = 50
        self.margin_right = 50

        # Zone centrale pour le placement des éléments
        self.valid_area = (
            self.margin_left, 
            self.margin_top, 
            self.canvas_width - self.margin_right, 
            self.canvas_height - self.margin_bottom
        )

        # Positions occupées
        self.occupied_positions = []  # Liste des positions occupées

        # Génération des polygones des rivières
        self.river_polygon = []
        self.generate_river_polygon(0, 200, 30, 70, 0.009, "horizontal")
        self.generate_river_polygon(900, 150, 30, 70, 0.02, "vertical")


        # Génération des villages et autres éléments
        self.village_positions = self.generate_positions(4, min_distance=150, element_type="village")
        self.mountain_positions = self.generate_positions(7, min_distance=100, element_type="mountain")
        self.tree_positions = self.generate_positions(10, min_distance=50, element_type="tree")

        # Initialisation des villages accessibles et ouverts
        self.villages_accessibles = {i: False for i in range(len(self.village_positions))}
        self.villages_accessibles[0] = True
        self.villages_ouverts = {}
        self.village_ids = {}

        # Création du fief
        self.create_fief()

    def obtenir_ressources_villages(self):
        """
        Retourne les ressources proches de chaque village sous forme d'une liste de dictionnaires.
        :return: Une liste contenant les ressources pour chaque village.
        """
        ressources_villages = []
        for i, village_position in enumerate(self.village_positions):
            resources = self.get_resources_near_village(village_position)
            ressources_villages.append({
                "village_id": i + 1,
                "position": village_position,
                "resources": resources
            })
        return ressources_villages
    
    def get_resources_near_village(self, village_index, radius=200):
        """
        Retourne les ressources proches d'un village dans un rayon donné.
        """
        village_position = self.village_positions[village_index]
        x_village, y_village = village_position[:2] 
        #x_village, y_village, _ = village_position
        resources = {"arbres": 0, "montagnes": 0, "rivières": 0}
        village_point = Point(x_village, y_village)  # Convertir la position du village en objet Point

        # Compter les arbres proches
        for x, y, _ in self.tree_positions:
            if village_point.distance(Point(x, y)) <= radius:
                resources["arbres"] += 1

        # Compter les montagnes proches
        for x, y, _ in self.mountain_positions:
            if village_point.distance(Point(x, y)) <= radius:
                resources["montagnes"] += 1

        # Vérifier si la position intersecte avec une rivière
        for polygon in self.river_polygon:
            river_polygon = Polygon(polygon)
            if river_polygon.distance(village_point) <= radius:
                resources["rivières"] += 1

        return resources


    def afficher_ressources_villages(self):
        """
        Affiche les ressources à proximité de chaque village.
        """
        for i, village_position in enumerate(self.village_positions):
            resources = self.get_resources_near_village(village_position)
            print(f"Village {i + 1} : {resources}")

    def afficher_ressources_villages_interface(self):
        """
        Affiche les ressources proches des villages dans une fenêtre Tkinter.
        """
        fenetre_ressources = tk.Toplevel(self.canvas.master)
        fenetre_ressources.title("Ressources des Villages")
        fenetre_ressources.geometry("400x400")
        fenetre_ressources.config(bg="#f8f9fa")

        tk.Label(fenetre_ressources, text="Ressources des Villages :", font=("Arial", 16, "bold"), bg="#f8f9fa").pack(pady=10)

        for i, village_position in enumerate(self.village_positions):
            resources = self.get_resources_near_village(village_position)
            text = (
                f"Village {i + 1} :\n"
                f"  - Arbres : {resources['arbres']}\n"
                f"  - Montagnes : {resources['montagnes']}\n"
                f"  - Rivières : {'Proche' if resources['rivières'] > 0 else 'Éloigné'}\n"
            )
            tk.Label(fenetre_ressources, text=text, bg="#f8f9fa", font=("Arial", 12)).pack(anchor="w", padx=10, pady=5)

    def calculer_prix_village(self, village_position):
        """
        Calcule le prix d'un village en fonction des ressources proches.
        :param village_position: La position (x, y) du village.
        :return: Le prix du village.
        """
        resources = self.get_resources_near_village(village_position)
        prix = (
            (resources["arbres"] * 200) +
            (resources["montagnes"] * 400) +
            (resources["rivières"] * 600)
        )
        return prix
    
    def afficher_villages_disponibles(self):
        """
        Affiche les villages disponibles à l'achat avec leurs prix.
        """
        fenetre_villages = tk.Toplevel(self.canvas.master)
        fenetre_villages.title("Villages Disponibles")
        fenetre_villages.geometry("400x400")
        fenetre_villages.config(bg="#f8f9fa")

        tk.Label(fenetre_villages, text="Villages Disponibles :", font=("Arial", 16, "bold"), bg="#f8f9fa").pack(pady=10)

        for i, village_position in enumerate(self.village_positions):
            prix = self.calculer_prix_village(village_position)
            text = f"Village {i + 1} : Prix : {prix} ressources"
            tk.Label(fenetre_villages, text=text, bg="#f8f9fa", font=("Arial", 12)).pack(anchor="w", padx=10, pady=5)

    
    def generate_positions(self, count, min_distance, element_type):
        positions = []
        for _ in range(count):
            for _ in range(100):  # Limite les tentatives pour éviter une boucle infinie
                x = random.randint(self.margin_left, self.canvas_width - self.margin_right)
                y = random.randint(self.margin_top, self.canvas_height - self.margin_bottom)
                if self.is_position_valid(x, y, min_distance, element_type):
                    bounding_box = self.get_element_bounding_box(x, y, element_type)
                    positions.append((x, y, element_type))  # Ajout de `element_type`
                    self.occupied_positions.append((x, y, element_type, bounding_box))
                    break
        return positions
    
    def create_fief(self):
        self.builder.create_field()
        self.create_river()

        # Extraire uniquement (x, y) des positions pour les arbres et montagnes
        self.builder.add_multiple_trees([(x, y) for x, y, _ in self.tree_positions])
        self.builder.add_multiple_mountains([(x, y) for x, y, _ in self.mountain_positions])
        #self.draw_debug_bounding_boxes(self.tree_positions, "tree")
        #self.draw_debug_bounding_boxes(self.mountain_positions, "mountain")
        #self.draw_debug_bounding_boxes(self.village_positions, "village")

        self.create_villages()
    
    def create_villages(self):
        for i, position in enumerate(self.village_positions):
            village_id = self.builder.create_castle_village(position[0], position[1], accessible=self.villages_accessibles[i])
            self.village_ids[i] = village_id

            if self.villages_accessibles[i]:
                self.make_village_interactive(village_id, i)

    def ajouter_joueur(self, joueur):
        """Ajoute un joueur à la liste des joueurs."""
        self.joueurs.append(joueur)

    def get_joueurs(self):
        """Retourne la liste des joueurs."""
        return self.joueurs
    def is_position_valid(self, x, y, min_distance, element_type):
        # Vérifie que la position respecte les marges
        if not (self.margin_left <= x <= self.canvas_width - self.margin_right and
                self.margin_top <= y <= self.canvas_height - self.margin_bottom):
            return False

        # Vérifie les positions occupées
        for position in self.occupied_positions:
            if len(position) != 4:
                continue
            ox, oy, _, _ = position
            if ((x - ox)**2 + (y - oy)**2)**0.5 < min_distance:
                return False

        # Vérifie si la position est dans la rivière ou dans les zones interdites
        if self.is_in_river_area(x, y, element_type) or is_in_forbidden_area(x, y, 30, 30):
            return False

        return True
    
    def is_in_river_area(self, x, y, element_type):
        """
        Vérifie si un élément est dans la zone d'une des rivières en utilisant son bounding box.
        """
        if hasattr(self, 'river_polygon') and self.river_polygon:
            # Créer un polygone pour l'élément à partir de son bounding box
            bounding_box = self.get_element_bounding_box(x, y, element_type)
            element_polygon = Polygon([
                (bounding_box[0], bounding_box[1]),  # Top-left
                (bounding_box[2], bounding_box[1]),  # Top-right
                (bounding_box[2], bounding_box[3]),  # Bottom-right
                (bounding_box[0], bounding_box[3])   # Bottom-left
            ])

            # Vérifier l'intersection avec chaque polygone de rivière
            for river_path in self.river_polygon:
                river_polygon = Polygon(river_path)
                if river_polygon.intersects(element_polygon):
                    return True

        return False


    def get_element_bounding_box(self, x, y, element_type):
        if element_type == "tree":
            foliage_size = 20  # Réduire la taille du feuillage
            element_left = x - foliage_size // 2
            element_top = y - foliage_size
            element_right = x + foliage_size // 2
            element_bottom = y + foliage_size
            return (element_left, element_top, element_right, element_bottom)

        elif element_type == "village":
            element_left = x - 8
            element_right = x + 68
            element_top = y - 30
            element_bottom = y + 45
            return (element_left, element_top, element_right, element_bottom)

        elif element_type == "mountain":
            size = 30  # Réduire légèrement la taille des montagnes
            element_left = x
            element_top = y
            element_right = x + size * 1.5
            element_bottom = y + size
            return (element_left, element_top, element_right, element_bottom)

        else:
            print(f"Erreur : type d'élément inconnu {element_type}.")
            return None

    def create_river(self):
        self.builder.create_sine_wave_river(0, 200, 30, 70, 0.009, "horizontal")
        self.builder.create_sine_wave_river(900, 265, 30, 70, 0.02, "vertical")

    def generate_river_polygon(self, start_x, start_y, river_width, amplitude, frequency, orientation="horizontal"):
        """
        Génère un polygone représentant une rivière et l'ajoute à self.river_polygon.
        """
        river_path = []

        if orientation == "horizontal":
            # Générer la partie supérieure du polygone
            for x in range(start_x, self.canvas_width, 5):
                y = start_y + amplitude * math.sin(frequency * x)
                river_path.append((x, y - river_width / 2))
            # Générer la partie inférieure du polygone
            for x in reversed(range(start_x, self.canvas_width, 5)):
                y = start_y + amplitude * math.sin(frequency * x)
                river_path.append((x, y + river_width / 2))
        elif orientation == "vertical":
            # Générer la partie gauche du polygone
            for y in range(start_y, self.canvas_height, 5):
                x = start_x + amplitude * math.sin(frequency * y)
                river_path.append((x - river_width / 2, y))
            # Générer la partie droite du polygone
            for y in reversed(range(start_y, self.canvas_height, 5)):
                x = start_x + amplitude * math.sin(frequency * y)
                river_path.append((x + river_width / 2, y))

        # Ajouter le polygone complet à la liste
        self.river_polygon.append(river_path)


    def make_village_interactive(self, village_id, village_index):
        self.canvas.tag_bind(village_id, "<Enter>", lambda e: self.on_village_hover(e, enter=True))
        self.canvas.tag_bind(village_id, "<Leave>", lambda e: self.on_village_hover(e, enter=False))
        self.canvas.tag_bind(village_id, "<ButtonPress-1>", lambda e: self.on_village_click(village_index))

    def on_village_hover(self, event, enter):
        cursor_style = "hand2" if enter else ""
        self.canvas.config(cursor=cursor_style)

    def fermer_village(self, village_index):
        if village_index in self.villages_ouverts:
            self.villages_ouverts[village_index].fermer_village()
            del self.villages_ouverts[village_index]

    def acheter_village(self, village_index):
        if village_index in self.villages_accessibles and not self.villages_accessibles[village_index]:
            self.villages_accessibles[village_index] = True
            village_id = self.village_ids[village_index]
            self.canvas.itemconfig(village_id, fill="grey")
            self.make_village_interactive(village_id, village_index)

    def draw_debug_bounding_boxes(self, positions, element_type):
        """Dessine les bounding boxes pour le débogage."""
        for x, y, _ in positions:
            bounding_box = self.get_element_bounding_box(x, y, element_type)
            if bounding_box:
                self.canvas.create_rectangle(
                    bounding_box[0], bounding_box[1],
                    bounding_box[2], bounding_box[3],
                    outline="red", dash=(4, 2)
                )
