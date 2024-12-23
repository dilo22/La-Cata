import math

class ElementBuilder:
    def __init__(self, canvas):
        self.canvas = canvas
        self.river_polygon = []

    def create_field(self):
        tile_size = 50
        for row in range(int(500 / tile_size)):
            for col in range(int(1400 / tile_size)):
                x = col * tile_size
                y = row * tile_size
                self.canvas.create_rectangle(x, y, x + tile_size, y + tile_size, fill="lightgreen", outline="")

    def create_castle_village(self, x, y, accessible=True, fill="gray"):
        base = self.canvas.create_rectangle(x, y, x + 60, y + 45, fill="gray", outline="black")
        if not accessible:
            self.canvas.itemconfig(base, fill="darkgray")
        tower_left = self.canvas.create_rectangle(x - 8, y - 15, x + 8, y, fill="dimgray", outline="black")
        tower_right = self.canvas.create_rectangle(x + 52, y - 15, x + 68, y, fill="dimgray", outline="black")
        flag_line = self.canvas.create_line(x + 30, y - 15, x + 30, y - 30, fill="black", width=2)
        flag = self.canvas.create_polygon(x + 30, y - 30, x + 45, y - 22, x + 30, y - 15, fill="red", outline="black")
        return base

    def generate_river_polygon(self, start_x, start_y, river_width, amplitude, frequency, orientation):
        """Génère les points d'un polygone pour représenter la rivière."""
        river_path = []

        if orientation == "horizontal":
            for x in range(start_x, 1400, 5):
                y = start_y + amplitude * math.sin(frequency * x)
                river_path.append((x, y))
            
            # Génération du polygone en tenant compte de la largeur
            for x in range(start_x, 1400, 5):
                y = start_y + amplitude * math.sin(frequency * x) + river_width
                river_path.append((x, y))
        else:
            for y in range(start_y, 750, 10):
                x = start_x + amplitude * math.sin(frequency * y)
                river_path.append((x, y))
            
            # Génération du polygone en tenant compte de la largeur
            for y in range(start_y, 750, 10):
                x = start_x + amplitude * math.sin(frequency * y) + river_width
                river_path.append((x, y))

        # Fermez le polygone
        river_path.append(river_path[0])

        # Stockez le polygone dans l'attribut
        self.river_polygon = river_path
        return river_path
    #def create_sine_wave_river(self, start_x, start_y, river_width, amplitude, frequency, orientation="horizontal"):
    def create_sine_wave_river(self, start_x, start_y, river_width, amplitude, frequency, orientation):
        """Crée une rivière sinusoïdale avec une largeur définie."""
        river_path_top = []
        river_path_bottom = []

        if orientation == "horizontal":
            for x in range(start_x, 1400, 5):
                y = start_y + amplitude * math.sin(frequency * x)
                #print("horizontal -> x= ",x,"y= ",y,"largeur x = ",x+river_width,"largeur y = ",y+river_width)
                river_path_top.append((x, y - river_width // 2))
                river_path_bottom.append((x, y + river_width // 2))
        else:
            for y in range(start_y, 750, 10):
                x = start_x + amplitude * math.sin(frequency * y)
                #print("vertical -> x= ",x,"y= ",y,"largeur x = ",x+river_width,"largeur y = ",y+river_width)
                river_path_top.append((x - river_width // 2, y))
                river_path_bottom.append((x + river_width // 2, y))

        # Construire un polygone fermé pour la rivière
        river_polygon = river_path_top + river_path_bottom[::-1]

        # Dessiner le polygone de la rivière
        self.canvas.create_polygon(river_polygon, fill="deepskyblue", outline="")
        
        # Stocker les coordonnées du polygone pour les tests de collision
        self.river_polygon = river_polygon




    def add_multiple_trees(self, positions):
        for x, y in positions:
            self.create_trees(x, y)
    
    def add_multiple_mountains(self, positions):
        for x, y in positions:
            self.create_mountains(x, y)

    def create_trees(self, x, y):
        foliage_size = 30
        self.canvas.create_rectangle(x + 8, y + 20, x + 18, y + 40, fill="saddlebrown", outline="")
        self.canvas.create_oval(x - foliage_size // 2 + 13, y - foliage_size + 20,
                        x + foliage_size // 2 + 13, y + 20, fill="green", outline="")

    def create_mountains(self, x, y, size=40):
        self.canvas.create_polygon(x, y + size, x + size, y, x + 2 * size, y + size, fill="saddlebrown", outline="black")


    def create_castle(self, x, y):
        # Position x, y est le coin inférieur gauche du château

        # Base du château
        castle_base_width = 150  # réduit de 200 à 150
        castle_base_height = 60  # réduit de 80 à 60
        self.canvas.create_rectangle(x, y - castle_base_height, x + castle_base_width, y, fill="#D3D3D3", outline="black")

        # Mur central avec créneaux
        wall_width = 120  # réduit de 170 à 120
        wall_height = 45  # réduit de 60 à 45
        wall_x = x + (castle_base_width - wall_width) / 2
        wall_y = y - castle_base_height - wall_height
        self.canvas.create_rectangle(wall_x, wall_y, wall_x + wall_width, wall_y + wall_height, fill="#A9A9A9", outline="black")

        # Tour centrale
        center_tower_width = 30  # réduit de 40 à 30
        center_tower_height = 60  # réduit de 80 à 60
        center_tower_x = wall_x + (wall_width - center_tower_width) / 2
        center_tower_y = wall_y - center_tower_height
        self.canvas.create_rectangle(center_tower_x, center_tower_y, center_tower_x + center_tower_width, center_tower_y + center_tower_height, fill="#808080", outline="black")

        # Créneaux du mur central
        crenel_width = 17  # réduit de 20 à 15
        crenel_height = 8  # réduit de 10 à 8
        for i in range(0, wall_width, crenel_width + 9):
            self.canvas.create_rectangle(wall_x + i, wall_y - crenel_height, wall_x + i + crenel_width, wall_y, fill="#A9A9A9", outline="black")

        # Toit de la tour centrale
        roof_height = 15  # réduit de 20 à 15
        self.canvas.create_polygon(
            center_tower_x, center_tower_y,
            center_tower_x + center_tower_width, center_tower_y,
            center_tower_x + center_tower_width / 2, center_tower_y - roof_height,
            fill="#FFA500", outline="black"
        )

        # Tours latérales
        side_tower_width = 22  # réduit de 30 à 22
        side_tower_height = 75  # réduit de 100 à 75
        left_tower_x = x -22
        right_tower_x = x + castle_base_width  - side_tower_width +22
        left_tower_y = y - side_tower_height
        right_tower_y = y - side_tower_height

        # Créer les deux tours latérales
        self.canvas.create_rectangle(left_tower_x, left_tower_y, left_tower_x + side_tower_width, y, fill="#808080", outline="black")
        self.canvas.create_rectangle(right_tower_x, right_tower_y, right_tower_x + side_tower_width, y, fill="#808080", outline="black")

        # Toits des tours latérales
        for tower_x in [left_tower_x, right_tower_x]:
            self.canvas.create_polygon(
                tower_x, left_tower_y,
                tower_x + side_tower_width, left_tower_y,
                tower_x + side_tower_width / 2, left_tower_y - roof_height,
                fill="#FFA500", outline="black"
            )

        # Drapeaux au sommet des toits des tours
        flag_height = 15  
        flag_width = 8  

        # Drapeau de la tour centrale
        center_flag_pole_x = center_tower_x + center_tower_width / 2
        center_flag_pole_y = center_tower_y - roof_height
        self.canvas.create_line(center_flag_pole_x, center_flag_pole_y, center_flag_pole_x, center_flag_pole_y - flag_height, fill="black", width=1)
        self.canvas.create_polygon(
            center_flag_pole_x, center_flag_pole_y - flag_height,
            center_flag_pole_x + flag_width, center_flag_pole_y - flag_height + 5,
            center_flag_pole_x, center_flag_pole_y - flag_height + 10,
            fill="red", outline="black"
        )

        # Drapeaux pour les tours latérales
        for tower_x in [left_tower_x + side_tower_width / 2, right_tower_x + side_tower_width / 2]:
            flag_pole_y = left_tower_y - roof_height 
            self.canvas.create_line(tower_x, flag_pole_y, tower_x, flag_pole_y - flag_height, fill="black", width=1)
            self.canvas.create_polygon(
                tower_x, flag_pole_y - flag_height,
                tower_x + flag_width, flag_pole_y - flag_height + 5,
                tower_x, flag_pole_y - flag_height + 10,
                fill="red", outline="black"
            )

        # Détails supplémentaires : porte principale
        door_width = 20  # réduit de 30 à 20
        door_height = 40  # réduit de 50 à 40
        door_x = x + castle_base_width / 2 - door_width / 2
        door_y = y - door_height
        self.canvas.create_rectangle(door_x, door_y, door_x + door_width, y, fill="#373334", outline="#373334")
        arc_radius = door_width / 2
        self.canvas.create_arc(door_x, door_y - arc_radius, door_x + door_width, door_y + arc_radius, start=0, extent=180, fill="#373334", outline="#654321")

        # Fenêtres à gauche et à droite de la porte
        window_width = 12  # réduit de 15 à 12
        window_height = 15  # réduit de 20 à 15
        window_arc_radius = window_width / 2

        # Fenêtre à gauche de la porte
        left_window_x = door_x - 35
        left_window_y = door_y - window_height + 5
        self.canvas.create_rectangle(left_window_x, left_window_y, left_window_x + window_width, door_y, fill="#373334", outline="#373334")
        self.canvas.create_arc(left_window_x, left_window_y - window_arc_radius, left_window_x + window_width, left_window_y + window_arc_radius, start=0, extent=180, fill="#373334", outline="#373334")

        # Fenêtre à droite de la porte
        right_window_x = door_x + door_width + 25
        right_window_y = door_y - window_height + 5
        self.canvas.create_rectangle(right_window_x, right_window_y, right_window_x + window_width, door_y, fill="#373334", outline="#373334")
        self.canvas.create_arc(right_window_x, right_window_y - window_arc_radius, right_window_x + window_width, right_window_y + window_arc_radius, start=0, extent=180, fill="#373334", outline="#373334")

        # Fenêtre centrale sur le mur central
        center_window_width = 15  # réduit de 20 à 15
        center_window_height = 18  # réduit de 25 à 18
        center_window_arc_radius = center_window_width / 2

        # Positionner la fenêtre centrale au milieu du mur central
        center_window_x = wall_x + (wall_width - center_window_width) / 2
        center_window_y = wall_y + (wall_height - center_window_height) / 2

        # Dessiner la fenêtre centrale sur le mur central
        self.canvas.create_rectangle(center_window_x, center_window_y, center_window_x + center_window_width, center_window_y + center_window_height, fill="#373334", outline="#373334")
        self.canvas.create_arc(center_window_x, center_window_y - center_window_arc_radius, center_window_x + center_window_width, center_window_y + center_window_arc_radius, start=0, extent=180, fill="#373334", outline="#373334")
    def create_church(self, x, y):
        # Base principale de l'église
        church_width = 100
        church_height = 120
        self.canvas.create_rectangle(x, y, x + church_width, y + church_height, fill="#d3d3d3", outline="black", width=2)

        # Trapèze gauche
        self.canvas.create_polygon(
            x-50, y+90,  # haut à gauche
            x, y+40,  # haut à droite
            x, y+120,  # bas à droite
            x-50, y+120,  # bas à gauche
            fill="#d3d3d3", outline="black", width=2
        )

        # Trapèze droit
        self.canvas.create_polygon(
            x+100, y+40,  # haut à gauche
            x+150, y+90,  # haut à droite
            x+150, y+120,  # bas à droite
            x+100, y+120,  # bas à gauche
            fill="#d3d3d3", outline="black", width=2
        )

        # Toits inclinés des extensions latérales
        self.canvas.create_polygon(x-50, y+90,
                                   x-50, y+100,
                                   x, y+50,
                                   x,y+40, 
                                   fill="#A0522D", outline="black", width=2)
        
        self.canvas.create_polygon(x+100, y+40,
                                   x+100, y+50,
                                   x+150, y+100,
                                   x+150,y+90,
                                   fill="#A0522D", outline="black", width=2)

        # Toit principal en triangle
        roof_height = 30
        triangle_top_x = x + church_width / 2
        triangle_top_y = y - roof_height
        self.canvas.create_polygon(
            x, y,
            x + church_width, y,
            triangle_top_x, triangle_top_y,
            fill="#A0522D", outline="black", width=2
        )

        # Croix dorée au sommet du toit
        cross_height = 20
        cross_bar_length = 10
        cross_x = triangle_top_x
        cross_y = triangle_top_y - cross_height
        self.canvas.create_line(cross_x, cross_y, cross_x, triangle_top_y, fill="gold", width=3)
        self.canvas.create_line(cross_x - cross_bar_length / 2, cross_y + cross_height / 4, cross_x + cross_bar_length / 2, cross_y + cross_height / 4, fill="gold", width=3)

        # Dimensions et position de la porte
        door_width = 30
        door_height = 50
        door_x = x + church_width / 2 - door_width / 2
        door_y = y + church_height - door_height

        # Dessiner la partie inférieure de la porte (rectangle)
        self.canvas.create_rectangle(
            door_x, door_y,
            door_x + door_width, y + church_height,
            fill="#A0522D", outline="#A0522D"
        )

        # Dessiner la partie supérieure de la porte (arc)
        arc_radius = door_width / 2
        self.canvas.create_arc(
            door_x, door_y - arc_radius,
            door_x + door_width, door_y + arc_radius,
            start=0, extent=180, fill="#A0522D", outline="#A0522D"
        )

        # Ajouter une ligne centrale plus foncée pour la division de la porte
        self.canvas.create_line(
            door_x + door_width / 2, door_y-15,
            door_x + door_width / 2, y + church_height,
            fill="saddlebrown", width=2
        )

        # Fenêtre ronde au-dessus de la porte
        window_radius = 15
        window_center_x = x + church_width / 2
        window_center_y = y + 30
        self.canvas.create_oval(
            window_center_x - window_radius, window_center_y - window_radius,
            window_center_x + window_radius, window_center_y + window_radius,
            fill="#999999", outline="#999999", width=2
        )

        # Fenêtres latérales dans les trapèzes
        side_window_width = 20
        side_window_height = 20

        # Fenêtre de gauche, ajustée pour être dans le trapèze gauche
        left_window_x = x-30
        left_window_y = y+90
        self.canvas.create_rectangle(
            left_window_x, left_window_y,
            left_window_x + side_window_width, left_window_y + side_window_height,
            fill="#999999", outline="#999999", width=2
        )

        # Fenêtre de droite, ajustée pour être dans le trapèze droit
        right_window_x = x+110
        right_window_y = y+90
        self.canvas.create_rectangle(
            right_window_x, right_window_y,
            right_window_x + side_window_width, right_window_y + side_window_height,
            fill="#999999", outline="#999999", width=2
        )
    def create_well(self,x,y):
        # Dessin d'un puits avec un toit en trois trapèzes
       

        # Base du puits (partie inférieure) - réduite
        self.canvas.create_rectangle(x - 40, y, x + 40, y + 45, fill="#D2691E", outline="black")  # Mur du puits
        for i in range(3):  # Dessin des briques
            self.canvas.create_rectangle(x - 28 + i * 20, y + 5, x - 12 + i * 20, y + 20, fill="#FFB366", outline="black")
            self.canvas.create_rectangle(x - 28 + i * 20, y + 25, x - 12 + i * 20, y + 40, fill="#FFB366", outline="black")

        # Colonnes du puits - réduites
        self.canvas.create_rectangle(x - 35, y - 50, x - 28, y, fill="#8B4513", outline="black")  # Colonne gauche
        self.canvas.create_rectangle(x + 28, y - 50, x + 35, y, fill="#8B4513", outline="black")  # Colonne droite

        # Toit du puits avec trois trapèzes
        # Trapèze inférieur
        self.canvas.create_polygon(x - 40, y - 50, x + 40, y - 50, x + 30, y - 65, x - 30, y - 65, fill="#CD853F", outline="black")
        # Trapèze du milieu
        self.canvas.create_polygon(x - 30, y - 65, x + 30, y - 65, x + 20, y - 80, x - 20, y - 80, fill="#CD853F", outline="black")
        # Trapèze supérieur
        self.canvas.create_polygon(x - 20, y - 80, x + 20, y - 80, x + 15, y - 90, x - 15, y - 90, fill="#CD853F", outline="black")

        # Corde et seau 
        self.canvas.create_line(x, y - 50, x, y - 20, fill="black", width=2)  # Corde plus courte
        self.canvas.create_rectangle(x - 5, y - 30, x + 5, y - 20, fill="sienna", outline="black")  # Seau plus petit

    def create_detailed_house(self, x, y):
        # Base de la maison
        self.canvas.create_rectangle(x, y, x + 100, y + 80, fill="lightgray", outline="black")

        # Toit de la maison
        self.canvas.create_polygon(x - 10, y, x + 50, y - 40, x + 110, y, fill="brown", outline="black")

        # Fenêtres avec volets
        self.canvas.create_rectangle(x + 15, y + 20, x + 35, y + 40, fill="white", outline="black")
        self.canvas.create_polygon(x + 10, y + 20, x + 15, y + 30, x + 10, y + 40, fill="darkred", outline="black")  # Volet gauche
        self.canvas.create_polygon(x + 35, y + 20, x + 40, y + 30, x + 35, y + 40, fill="darkred", outline="black")  # Volet droit

        self.canvas.create_rectangle(x + 65, y + 20, x + 85, y + 40, fill="white", outline="black")
        self.canvas.create_polygon(x + 60, y + 20, x + 65, y + 30, x + 60, y + 40, fill="darkred", outline="black")  # Volet gauche
        self.canvas.create_polygon(x + 85, y + 20, x + 90, y + 30, x + 85, y + 40, fill="darkred", outline="black")  # Volet droit

        # Porte
        self.canvas.create_rectangle(x + 45, y + 50, x + 65, y + 80, fill="brown", outline="black")
        self.canvas.create_line(x + 50, y + 50, x + 50, y + 80, fill="black")  # Ligne au centre de la porte
        self.canvas.create_oval(x + 55, y + 65, x + 57, y + 67, fill="black")  # Poignée de la porte

        # Cheminée
        self.canvas.create_rectangle(x + 70, y - 30, x + 80, y - 10, fill="gray", outline="black")
        self.canvas.create_line(x + 75, y - 30, x + 75, y - 40, fill="black")  # Fumée (ligne simple)

    def create_mill(self, x, y):
        # Centre du moulin
        center_x, center_y = x + 30, y + 100  # Positionner le centre en fonction de la base

        # Rayon et couleurs des cercles du centre
        outer_radius = 15
        middle_radius = 10
        inner_radius = 5

        # Décalage pour éloigner les rectangles des ailes du centre
        offset_from_center = 10  

        # Dessiner le toit triangulaire en arrière-plan
        triangle_height = 60  # Hauteur du triangle
        triangle_base = 80    # Largeur de la base du triangle

        # Points pour dessiner le triangle
        triangle_top_x = center_x
        triangle_top_y = center_y - 100  # Position haute du triangle par rapport au centre
        triangle_left_x = center_x - triangle_base / 2
        triangle_left_y = center_y
        triangle_right_x = center_x + triangle_base / 2
        triangle_right_y = center_y

        self.canvas.create_polygon(
            triangle_top_x, triangle_top_y,
            triangle_left_x, triangle_left_y,
            triangle_right_x, triangle_right_y,
            fill="#8B4513", outline="black", width=2
        )

        # Dessiner la base rectangulaire du moulin sous le triangle
        rectangle_height = 140  # Hauteur du rectangle
        rectangle_width = triangle_base  # Largeur du rectangle, égale à la base du triangle

        # Points pour dessiner le rectangle
        rectangle_top_left_x = triangle_left_x
        rectangle_top_left_y = triangle_left_y
        rectangle_bottom_right_x = triangle_right_x
        rectangle_bottom_right_y = triangle_left_y + rectangle_height

        self.canvas.create_rectangle(
            rectangle_top_left_x, rectangle_top_left_y,
            rectangle_bottom_right_x, rectangle_bottom_right_y,
            fill="gray", outline="black", width=2
        )

        # Dessiner la porte en bois avec des détails au centre de la base
        door_width = 30  # Largeur de la porte
        door_height = 60  # Hauteur de la porte
        door_top_left_x = center_x - door_width / 2
        door_top_left_y = rectangle_bottom_right_y - door_height
        door_bottom_right_x = center_x + door_width / 2
        door_bottom_right_y = rectangle_bottom_right_y

        # Dessiner le rectangle principal de la porte
        self.canvas.create_rectangle(
            door_top_left_x, door_top_left_y,
            door_bottom_right_x, door_bottom_right_y,
            fill="#A0522D", outline="black", width=2
        )

        # Ajouter des planches verticales
        plank_count = 2
        plank_spacing = door_width / (plank_count + 1)
        for i in range(1, plank_count + 1):
            plank_x = door_top_left_x + i * plank_spacing
            self.canvas.create_line(plank_x, door_top_left_y, plank_x, door_bottom_right_y, fill="black", width=1)

        # Ajouter des barres horizontales pour structurer la porte
        bar_height = 5  # Hauteur des barres horizontales
        self.canvas.create_rectangle(
            door_top_left_x, door_top_left_y + 15,
            door_bottom_right_x, door_top_left_y + 15 + bar_height,
            fill="#8B4513", outline="black"
        )
        self.canvas.create_rectangle(
            door_top_left_x, door_bottom_right_y - 15 - bar_height,
            door_bottom_right_x, door_bottom_right_y - 15,
            fill="#8B4513", outline="black"
        )

        #poignée circulaire
        handle_radius = 2
        handle_x = door_top_left_x + door_width / 3
        handle_y = (door_top_left_y + door_bottom_right_y) / 2
        self.canvas.create_oval(
            handle_x - handle_radius, handle_y - handle_radius,
            handle_x + handle_radius, handle_y + handle_radius,
            fill="black"
        )

        #charnières
        hinge_width = 7
        hinge_height = 2
        self.canvas.create_rectangle(
            door_bottom_right_x - hinge_width, door_top_left_y + 10,
            door_bottom_right_x, door_top_left_y + 10 + hinge_height,
            fill="gray", outline="black"
        )
        self.canvas.create_rectangle(
            door_bottom_right_x - hinge_width, door_bottom_right_y - 10 - hinge_height,
            door_bottom_right_x, door_bottom_right_y - 10,
            fill="gray", outline="black"
        )

        # Dessiner les cercles concentriques au centre, au-dessus du toit et de la base
        self.canvas.create_oval(
            center_x - outer_radius, center_y - outer_radius,
            center_x + outer_radius, center_y + outer_radius,
            fill="saddlebrown", outline="black", width=2
        )

        self.canvas.create_oval(
            center_x - middle_radius, center_y - middle_radius,
            center_x + middle_radius, center_y + middle_radius,
            fill="dimgray", outline="black", width=2
        )

        self.canvas.create_oval(
            center_x - inner_radius, center_y - inner_radius,
            center_x + inner_radius, center_y + inner_radius,
            fill="brown", outline="black", width=2
        )

        # Fonction pour dessiner une aile détaillée du moulin
        def dessiner_aile_detaillée(angle):
            length = 60  # Longueur de l'aile
            width = 10   # Largeur de l'aile
            segments = 3  # Nombre de segments pour l'effet détaillé

            # Calculer les points de la ligne centrale de l'aile
            end_x = center_x + (outer_radius + length) * math.cos(angle)
            end_y = center_y + (outer_radius + length) * math.sin(angle)

            # Dessiner la ligne centrale de l'aile
            self.canvas.create_line(center_x, center_y, end_x, end_y, fill="#724f3c", width=4)

            # Dessiner les segments autour de la ligne centrale
            for i in range(segments):
                segment_start_x = center_x + (outer_radius + offset_from_center + i * (length / segments)) * math.cos(angle)
                segment_start_y = center_y + (outer_radius + offset_from_center + i * (length / segments)) * math.sin(angle)
                segment_end_x = center_x + (outer_radius + offset_from_center + (i + 1) * (length / segments)) * math.cos(angle)
                segment_end_y = center_y + (outer_radius + offset_from_center + (i + 1) * (length / segments)) * math.sin(angle)
                
                # Calculer les décalages pour la largeur de chaque segment
                offset_x = width * math.cos(angle + math.pi / 2)
                offset_y = width * math.sin(angle + math.pi / 2)
                
                # Dessiner chaque segment comme un rectangle en contour
                self.canvas.create_polygon(
                    segment_start_x - offset_x, segment_start_y - offset_y,
                    segment_start_x + offset_x, segment_start_y + offset_y,
                    segment_end_x + offset_x, segment_end_y + offset_y,
                    segment_end_x - offset_x, segment_end_y - offset_y,
                    outline="#875638", fill="", width=2
                )

        # Dessiner les quatre ailes avec une rotation initiale de 30 degrés
        initial_angle = math.pi / 6  # 30 degrés en radians
        for i in range(4):
            angle = initial_angle + i * math.pi / 2  # Ajouter 90 degrés pour chaque aile
            dessiner_aile_detaillée(angle)



    def get_element_size(self, element_type):

        """Retourne la taille (largeur, hauteur) de l'élément en fonction de son type."""
        if element_type == "tree":
            foliage_size = 30
            trunk_width = 10
            trunk_height = 20
            width = foliage_size
            height = foliage_size + trunk_height
            return (width, height)

        elif element_type == "village":
            castle_width = 60
            castle_height = 60
            return (castle_width, castle_height)

        elif element_type == "mountain":
            mountain_base = 40
            mountain_height = 40
            return (mountain_base, mountain_height)

        # Ajouter d'autres éléments ici si nécessaire
        else:
            return None
        bounding_box
    def get_element_bounding_box(self, x, y, element_type):
        """
        Retourne les limites exactes (bounding box) d'un élément à partir de sa position (x, y).
        Cette méthode calcule la zone occupée par l'élément pour permettre des vérifications (par exemple, collisions).
        """
        if element_type == "tree":
            # Taille définie dans la création des arbres
            foliage_size = 30  # Taille du feuillage
            trunk_width = 10   # Largeur du tronc
            trunk_height = 20  # Hauteur du tronc

            element_left = x - foliage_size // 2 + 13
            element_top = y - foliage_size + 20
            element_right = x + foliage_size // 2 + 13
            element_bottom = y + trunk_height + foliage_size - 10  # Feuillage + tronc
            return (element_left, element_top, element_right, element_bottom)

        elif element_type == "village":
            # Dimensions du village tirées de create_castle_village
            element_left = x - 8  # Tour gauche
            element_top = y - 30  # Haut du drapeau
            element_right = x + 68  # Tour droite
            element_bottom = y + 45  # Bas de la base
            return (element_left, element_top, element_right, element_bottom)

        elif element_type == "mountain":
            # Taille dynamique de la montagne (par défaut 40)
            size = 40  # La base est définie comme 2 * size
            element_left = x  # Base gauche
            element_top = y  # Sommet
            element_right = x + 2 * size  # Base droite
            element_bottom = y + size  # Bas
            return (element_left, element_top, element_right, element_bottom)

        else:
            print(f"Erreur : type d'élément inconnu '{element_type}'.")
            return None

