import random
import math
from shapely.geometry import Polygon
from element.construction import ElementBuilder
from element.zones_interdites import is_in_forbidden_area

class Fief:
    def __init__(self, canvas, on_village_click=None):
        self.canvas = canvas
        self.on_village_click = on_village_click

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

    def generate_positions(self, count, min_distance, element_type):
        positions = []
        for _ in range(count):
            for _ in range(100):  # Limite les tentatives pour éviter une boucle infinie
                x = random.randint(self.margin_left, self.canvas_width - self.margin_right)
                y = random.randint(self.margin_top, self.canvas_height - self.margin_bottom)
                if self.is_position_valid(x, y, min_distance, element_type):
                    bounding_box = self.get_element_bounding_box(x, y, element_type)
                    positions.append((x, y, element_type))
                    self.occupied_positions.append((x, y, element_type, bounding_box))
                    break
        return positions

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
        Vérifie si un élément est dans la zone de la rivière en utilisant son bounding box.
        """
        if hasattr(self, 'river_polygon') and self.river_polygon:
            bounding_box = self.get_element_bounding_box(x, y, element_type)
            element_polygon = Polygon([
                (bounding_box[0], bounding_box[1]),
                (bounding_box[2], bounding_box[1]),
                (bounding_box[2], bounding_box[3]),
                (bounding_box[0], bounding_box[3])
            ])
            river_polygon = Polygon(self.river_polygon)
            return river_polygon.intersects(element_polygon)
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


    def create_fief(self):
        self.builder.create_field()
        self.create_river()

        # Extraire uniquement (x, y) des positions pour les arbres et montagnes
        self.builder.add_multiple_trees([(x, y) for x, y, _ in self.tree_positions])
        self.builder.add_multiple_mountains([(x, y) for x, y, _ in self.mountain_positions])
        self.draw_debug_bounding_boxes(self.tree_positions, "tree")
        self.draw_debug_bounding_boxes(self.mountain_positions, "mountain")
        self.draw_debug_bounding_boxes(self.village_positions, "village")

        self.create_villages()

    def create_river(self):
        self.builder.create_sine_wave_river(0, 200, 30, 70, 0.009, "horizontal")
        self.builder.create_sine_wave_river(900, 265, 30, 70, 0.02, "vertical")

    def generate_river_polygon(self, start_x, start_y, river_width, amplitude, frequency, orientation="horizontal"):
        river_path = []
        if orientation == "horizontal":
            for x in range(start_x, self.canvas_width, 5):
                y = start_y + amplitude * math.sin(frequency * x)
                river_path.append((x, y - river_width / 2))
            for x in reversed(range(start_x, self.canvas_width, 5)):
                y = start_y + amplitude * math.sin(frequency * x)
                river_path.append((x, y + river_width / 2))
        elif orientation == "vertical":
            for y in range(start_y, self.canvas_height, 5):
                x = start_x + amplitude * math.sin(frequency * y)
                river_path.append((x - river_width / 2, y))
            for y in reversed(range(start_y, self.canvas_height, 5)):
                x = start_x + amplitude * math.sin(frequency * y)
                river_path.append((x + river_width / 2, y))
        self.river_polygon = river_path

    def create_villages(self):
        for i, position in enumerate(self.village_positions):
            village_id = self.builder.create_castle_village(position[0], position[1], accessible=self.villages_accessibles[i])
            self.village_ids[i] = village_id

            if self.villages_accessibles[i]:
                self.make_village_interactive(village_id, i)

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
