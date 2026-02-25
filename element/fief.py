import random
import math
from shapely.geometry import Polygon
from element.construction import Construction
import tkinter as tk
from element.zones_interdites import est_dans_zone_interdite
from shapely.geometry import Point

class Fief:
    def __init__(self, canvas, on_village_click=None):
        self.canvas = canvas
        self.on_village_click = on_village_click
        self.joueurs = []  # Liste des nobles participant au jeu

        # Initialisation de la classe Construction pour gérer les éléments du fief
        self.construction = Construction(canvas)

        # Dimensions du canvas
        self.largeur_canvas = int(self.canvas['width'])
        self.hauteur_canvas = int(self.canvas['height'])
        self.en_mode_achat = False

        # Initialisation des marges (pour définir les zones valides)
        self.marge_haut = 50
        self.marge_bas = 50
        self.marge_gauche = 50
        self.marge_droite = 50

        # Zone centrale pour le placement des éléments
        self.zone_valide = (
            self.marge_gauche,
            self.marge_haut,
            self.largeur_canvas - self.marge_droite,
            self.hauteur_canvas - self.marge_bas
        )

        # Positions déjà occupées (liste des positions sous forme de tuples)
        self.positions_occupees = []



        # Génération des polygones des rivières
        self.polygone_riviere = []
        self.generer_polygone_riviere(0, 200, 30, 70, 0.009, "horizontal")
        self.generer_polygone_riviere(900, 150, 30, 70, 0.02, "vertical")


        # Génération des villages et autres éléments
        self.village_positions = self.generer_positions(4, min_distance=150, element_type="village")
        self.montagne_positions = self.generer_positions(7, min_distance=100, element_type="montagne")
        self.tree_positions = self.generer_positions(10, min_distance=50, element_type="arbre")

        # Initialisation des villages accessibles et ouverts
        self.villages_accessibles = {i: False for i in range(len(self.village_positions))}
        self.villages_accessibles[0] = True
        self.villages_ouverts = {}
        self.village_ids = {}

        # Création du fief
        self.creer_fief()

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
      
        resources = {"arbres": 0, "montagnes": 0, "rivières": 0}
        village_point = Point(x_village, y_village)  

        # Compter les arbres proches
        for x, y, _ in self.tree_positions:
            if village_point.distance(Point(x, y)) <= radius:
                resources["arbres"] += 1

        # Compter les montagnes proches
        for x, y, _ in self.montagne_positions:
            if village_point.distance(Point(x, y)) <= radius:
                resources["montagnes"] += 1

        # Vérifier si la position intersecte avec une rivière
        for polygon in self.polygone_riviere:
            polygone_riviere = Polygon(polygon)
            if polygone_riviere.distance(village_point) <= radius:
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

    
    def generer_positions(self, count, min_distance, element_type):
        positions = []
        for _ in range(count):
            for _ in range(100): 
                x = random.randint(self.marge_gauche, self.largeur_canvas- self.marge_droite)
                y = random.randint(self.marge_haut, self.hauteur_canvas- self.marge_bas)
                if self.position_valide(x, y, min_distance, element_type):
                    bounding_box = self.obtenir_bounding_box_element(x, y, element_type)
                    positions.append((x, y, element_type)) 
                    self.positions_occupees.append((x, y, element_type, bounding_box))
                    break
        return positions
    
    def creer_fief(self):
        """
        Initialise le fief en créant le champ, les rivières, les arbres, les montagnes, et les villages.
        """
        self.construction.creer_champ()
        self.creer_riviere()

        # Extraire uniquement (x, y) des positions pour les arbres et montagnes
        self.construction.ajouter_arbres([(x, y) for x, y, _ in self.tree_positions])
        self.construction.ajouter_montagnes([(x, y) for x, y, _ in self.montagne_positions])

        self.creer_villages()
    
    def creer_villages(self):
        for i, position in enumerate(self.village_positions):
            village_id = self.construction.creer_village_chateau(position[0], position[1], accessible=self.villages_accessibles[i])
            self.village_ids[i] = village_id

            if self.villages_accessibles[i]:
                self.rendre_village_interactive(village_id, i)

    def ajouter_joueur(self, joueur):
        """Ajoute un joueur à la liste des joueurs."""
        self.joueurs.append(joueur)

    def position_valide(self, x, y, distance_min, type_element):
        """
        Vérifie si une position est valide pour placer un élément.
        """
        # Vérifie que la position respecte les marges
        if not (self.marge_gauche <= x <= self.largeur_canvas - self.marge_droite and
                self.marge_haut <= y <= self.hauteur_canvas - self.marge_bas):
            return False

        # Vérifie les positions déjà occupées
        for position in self.positions_occupees:
            if len(position) != 4:
                continue
            ox, oy, _, _ = position
            if ((x - ox) ** 2 + (y - oy) ** 2) ** 0.5 < distance_min:
                return False

        # Vérifie si la position est dans une rivière ou une zone interdite
        if self.est_dans_zone_riviere(x, y, type_element) or est_dans_zone_interdite(x, y, 30, 30):
            return False

        return True

    
    def est_dans_zone_riviere(self, x, y, type_element):
        """
        Vérifie si un élément est dans la zone d'une des rivières en utilisant son bounding box.
        """
        if hasattr(self, 'polygone_riviere') and self.polygone_riviere:
            # Récupérer la bounding box de l'élément
            bounding_box = self.obtenir_bounding_box_element(x, y, type_element)
            if not bounding_box:
                print(f"Erreur : Impossible d'obtenir la bounding box pour l'élément de type '{type_element}'.")
                return False

            # Créer un polygone pour l'élément à partir de sa bounding box
            element_polygon = Polygon([
                (bounding_box[0], bounding_box[1]),  # Haut gauche
                (bounding_box[2], bounding_box[1]),  # Haut droite
                (bounding_box[2], bounding_box[3]),  # Bas droite
                (bounding_box[0], bounding_box[3])   # Bas gauche
            ])

            # Vérifier l'intersection avec chaque polygone de rivière
            for chemin_riviere in self.polygone_riviere:
                polygone_riviere = Polygon(chemin_riviere)
                if polygone_riviere.intersects(element_polygon):
                    return True

        return False



    def obtenir_bounding_box_element(self, x, y, type_element):
        if type_element == "arbre":
            taille_feuillage = 20  # Taille réduite du feuillage
            gauche = x - taille_feuillage // 2
            haut = y - taille_feuillage
            droite = x + taille_feuillage // 2
            bas = y + taille_feuillage
            return (gauche, haut, droite, bas)

        elif type_element == "village":
            gauche = x - 8
            droite = x + 68
            haut = y - 30
            bas = y + 45
            return (gauche, haut, droite, bas)

        elif type_element == "montagne":
            taille = 30  # Taille légèrement réduite
            gauche = x
            haut = y
            droite = x + taille * 1.5
            bas = y + taille
            return (gauche, haut, droite, bas)

        else:
            print(f"Erreur : type d'élément inconnu '{type_element}'.")
            return None


    def creer_riviere(self):
        self.construction.creer_riviere_sinusoidale(0, 200, 30, 70, 0.009, "horizontal")
        self.construction.creer_riviere_sinusoidale(900, 265, 30, 70, 0.02, "vertical")

    def generer_polygone_riviere(self, start_x, start_y, riviere_width, amplitude, frequency, orientation="horizontal"):
        """
        Génère un polygone représentant une rivière et l'ajoute à self.river_polygon.
        """
        riviere_chemin = []

        if orientation == "horizontal":
            # Générer la partie supérieure du polygone
            for x in range(start_x, self.largeur_canvas, 5):
                y = start_y + amplitude * math.sin(frequency * x)
                riviere_chemin.append((x, y - riviere_width / 2))
            # Générer la partie inférieure du polygone
            for x in reversed(range(start_x, self.largeur_canvas, 5)):
                y = start_y + amplitude * math.sin(frequency * x)
                riviere_chemin.append((x, y + riviere_width / 2))
        elif orientation == "vertical":
            # Générer la partie gauche du polygone
            for y in range(start_y, self.hauteur_canvas, 5):
                x = start_x + amplitude * math.sin(frequency * y)
                riviere_chemin.append((x - riviere_width / 2, y))
            # Générer la partie droite du polygone
            for y in reversed(range(start_y, self.hauteur_canvas, 5)):
                x = start_x + amplitude * math.sin(frequency * y)
                riviere_chemin.append((x + riviere_width / 2, y))

        # Ajouter le polygone complet à la liste
        self.polygone_riviere.append(riviere_chemin)


    def rendre_village_interactive(self, village_id, village_index):
        self.canvas.tag_bind(village_id, "<Enter>", lambda e: self.survol_village(e, entrer=True))
        self.canvas.tag_bind(village_id, "<Leave>", lambda e: self.survol_village(e, entrer=False))
        self.canvas.tag_bind(village_id, "<ButtonPress-1>", lambda e: self.on_village_click(village_index))

    def survol_village(self, event, entrer):
        """
        Change le style du curseur lorsque l'utilisateur survole un village.
        """
        style_curseur = "hand2" if entrer else ""
        self.canvas.config(cursor=style_curseur)


    def fermer_village(self, village_index):
        if village_index in self.villages_ouverts:
            self.villages_ouverts[village_index].fermer_village()
            del self.villages_ouverts[village_index]

    def acheter_village(self, village_index):
        if village_index in self.villages_accessibles and not self.villages_accessibles[village_index]:
            self.villages_accessibles[village_index] = True
            village_id = self.village_ids[village_index]
            self.canvas.itemconfig(village_id, fill="grey")
            self.rendre_village_interactive(village_id, village_index)

