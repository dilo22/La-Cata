import math

class Construction:
    def __init__(self, canvas):
        self.canvas = canvas
        self.polygone_riviere = []

    def creer_champ(self):
        taille_tile = 50
        for ligne in range(int(500 / taille_tile)):
            for colonne in range(int(1400 / taille_tile)):
                x = colonne * taille_tile
                y = ligne * taille_tile
                self.canvas.create_rectangle(x, y, x + taille_tile, y + taille_tile, fill="lightgreen", outline="")

    def creer_village_chateau(self, x, y, accessible=True, couleur="gray"):
        base = self.canvas.create_rectangle(x, y, x + 60, y + 45, fill=couleur, outline="black")
        if not accessible:
            self.canvas.itemconfig(base, fill="darkgray")
        tour_gauche = self.canvas.create_rectangle(x - 8, y - 15, x + 8, y, fill="dimgray", outline="black")
        tour_droite = self.canvas.create_rectangle(x + 52, y - 15, x + 68, y, fill="dimgray", outline="black")
        ligne_drapeau = self.canvas.create_line(x + 30, y - 15, x + 30, y - 30, fill="black", width=2)
        drapeau = self.canvas.create_polygon(x + 30, y - 30, x + 45, y - 22, x + 30, y - 15, fill="red", outline="black")
        return base

    def generer_polygone_riviere(self, depart_x, depart_y, largeur_riviere, amplitude, frequence, orientation):
        chemin_riviere = []

        if orientation == "horizontal":
            for x in range(depart_x, 1400, 5):
                y = depart_y + amplitude * math.sin(frequence * x)
                chemin_riviere.append((x, y))
            for x in range(depart_x, 1400, 5):
                y = depart_y + amplitude * math.sin(frequence * x) + largeur_riviere
                chemin_riviere.append((x, y))
        else:
            for y in range(depart_y, 750, 10):
                x = depart_x + amplitude * math.sin(frequence * y)
                chemin_riviere.append((x, y))
            for y in range(depart_y, 750, 10):
                x = depart_x + amplitude * math.sin(frequence * y) + largeur_riviere
                chemin_riviere.append((x, y))

        chemin_riviere.append(chemin_riviere[0])
        self.polygone_riviere = chemin_riviere
        return chemin_riviere

    
    def creer_riviere_sinusoidale(self, depart_x, depart_y, largeur_riviere, amplitude, frequence, orientation):
        chemin_riviere_haut = []
        chemin_riviere_bas = []

        if orientation == "horizontal":
            for x in range(depart_x, 1400, 5):
                y = depart_y + amplitude * math.sin(frequence * x)
                chemin_riviere_haut.append((x, y - largeur_riviere // 2))
                chemin_riviere_bas.append((x, y + largeur_riviere // 2))
        else:
            for y in range(depart_y, 750, 10):
                x = depart_x + amplitude * math.sin(frequence * y)
                chemin_riviere_haut.append((x - largeur_riviere // 2, y))
                chemin_riviere_bas.append((x + largeur_riviere // 2, y))

        polygone_riviere = chemin_riviere_haut + chemin_riviere_bas[::-1]
        self.canvas.create_polygon(polygone_riviere, fill="deepskyblue", outline="")
        self.polygone_riviere = polygone_riviere




    def ajouter_arbres(self, positions):
        for x, y in positions:
            self.creer_arbres(x, y)

    def ajouter_montagnes(self, positions):
        for x, y in positions:
            self.creer_montagnes(x, y)

    def creer_arbres(self, x, y):
        taille_feuillage = 30
        self.canvas.create_rectangle(x + 8, y + 20, x + 18, y + 40, fill="saddlebrown", outline="")
        self.canvas.create_oval(x - taille_feuillage // 2 + 13, y - taille_feuillage + 20,
                        x + taille_feuillage // 2 + 13, y + 20, fill="green", outline="")

    def creer_montagnes(self, x, y, size=40):
        self.canvas.create_polygon(x, y + size, x + size, y, x + 2 * size, y + size, fill="saddlebrown", outline="black")


    def creer_chateau(self, x, y):
        largeur_base = 150
        hauteur_base = 60
        self.canvas.create_rectangle(x, y - hauteur_base, x + largeur_base, y, fill="#D3D3D3", outline="black")

        largeur_mur = 120
        hauteur_mur = 45
        x_mur = x + (largeur_base - largeur_mur) / 2
        y_mur = y - hauteur_base - hauteur_mur
        self.canvas.create_rectangle(x_mur, y_mur, x_mur + largeur_mur, y_mur + hauteur_mur, fill="#A9A9A9", outline="black")

        largeur_tour_centrale = 30
        hauteur_tour_centrale = 60
        x_tour_centrale = x_mur + (largeur_mur - largeur_tour_centrale) / 2
        y_tour_centrale = y_mur - hauteur_tour_centrale
        self.canvas.create_rectangle(x_tour_centrale, y_tour_centrale, x_tour_centrale + largeur_tour_centrale, y_tour_centrale + hauteur_tour_centrale, fill="#808080", outline="black")

        largeur_creneau = 17
        hauteur_creneau = 8
        for i in range(0, int(largeur_mur), largeur_creneau + 9):
            self.canvas.create_rectangle(x_mur + i, y_mur - hauteur_creneau, x_mur + i + largeur_creneau, y_mur, fill="#A9A9A9", outline="black")

        hauteur_toit = 15
        self.canvas.create_polygon(
            x_tour_centrale, y_tour_centrale,
            x_tour_centrale + largeur_tour_centrale, y_tour_centrale,
            x_tour_centrale + largeur_tour_centrale / 2, y_tour_centrale - hauteur_toit,
            fill="#FFA500", outline="black"
        )

        largeur_tour_laterale = 22
        hauteur_tour_laterale = 75
        x_tour_gauche = x - 22
        x_tour_droite = x + largeur_base - largeur_tour_laterale + 22
        y_tour_gauche = y - hauteur_tour_laterale
        y_tour_droite = y - hauteur_tour_laterale

        self.canvas.create_rectangle(x_tour_gauche, y_tour_gauche, x_tour_gauche + largeur_tour_laterale, y, fill="#808080", outline="black")
        self.canvas.create_rectangle(x_tour_droite, y_tour_droite, x_tour_droite + largeur_tour_laterale, y, fill="#808080", outline="black")

        for x_tour in [x_tour_gauche, x_tour_droite]:
            self.canvas.create_polygon(
                x_tour, y_tour_gauche,
                x_tour + largeur_tour_laterale, y_tour_gauche,
                x_tour + largeur_tour_laterale / 2, y_tour_gauche - hauteur_toit,
                fill="#FFA500", outline="black"
            )

        hauteur_drapeau = 15
        largeur_drapeau = 8

        x_poteau_centre = x_tour_centrale + largeur_tour_centrale / 2
        y_poteau_centre = y_tour_centrale - hauteur_toit
        self.canvas.create_line(x_poteau_centre, y_poteau_centre, x_poteau_centre, y_poteau_centre - hauteur_drapeau, fill="black", width=1)
        self.canvas.create_polygon(
            x_poteau_centre, y_poteau_centre - hauteur_drapeau,
            x_poteau_centre + largeur_drapeau, y_poteau_centre - hauteur_drapeau + 5,
            x_poteau_centre, y_poteau_centre - hauteur_drapeau + 10,
            fill="red", outline="black"
        )

        for x_tour in [x_tour_gauche + largeur_tour_laterale / 2, x_tour_droite + largeur_tour_laterale / 2]:
            y_poteau = y_tour_gauche - hauteur_toit
            self.canvas.create_line(x_tour, y_poteau, x_tour, y_poteau - hauteur_drapeau, fill="black", width=1)
            self.canvas.create_polygon(
                x_tour, y_poteau - hauteur_drapeau,
                x_tour + largeur_drapeau, y_poteau - hauteur_drapeau + 5,
                x_tour, y_poteau - hauteur_drapeau + 10,
                fill="red", outline="black"
            )

        largeur_porte = 20
        hauteur_porte = 40
        x_porte = x + largeur_base / 2 - largeur_porte / 2
        y_porte = y - hauteur_porte
        self.canvas.create_rectangle(x_porte, y_porte, x_porte + largeur_porte, y, fill="#373334", outline="#373334")
        rayon_arc = largeur_porte / 2
        self.canvas.create_arc(x_porte, y_porte - rayon_arc, x_porte + largeur_porte, y_porte + rayon_arc, start=0, extent=180, fill="#373334", outline="#654321")

        largeur_fenetre = 12
        hauteur_fenetre = 15
        rayon_arc_fenetre = largeur_fenetre / 2

        x_fenetre_gauche = x_porte - 35
        y_fenetre_gauche = y_porte - hauteur_fenetre + 5
        self.canvas.create_rectangle(x_fenetre_gauche, y_fenetre_gauche, x_fenetre_gauche + largeur_fenetre, y_porte, fill="#373334", outline="#373334")
        self.canvas.create_arc(x_fenetre_gauche, y_fenetre_gauche - rayon_arc_fenetre, x_fenetre_gauche + largeur_fenetre, y_fenetre_gauche + rayon_arc_fenetre, start=0, extent=180, fill="#373334", outline="#373334")

        x_fenetre_droite = x_porte + largeur_porte + 25
        y_fenetre_droite = y_porte - hauteur_fenetre + 5
        self.canvas.create_rectangle(x_fenetre_droite, y_fenetre_droite, x_fenetre_droite + largeur_fenetre, y_porte, fill="#373334", outline="#373334")
        self.canvas.create_arc(x_fenetre_droite, y_fenetre_droite - rayon_arc_fenetre, x_fenetre_droite + largeur_fenetre, y_fenetre_droite + rayon_arc_fenetre, start=0, extent=180, fill="#373334", outline="#373334")

        largeur_fenetre_centrale = 15
        hauteur_fenetre_centrale = 18
        rayon_arc_fenetre_centrale = largeur_fenetre_centrale / 2

        x_fenetre_centrale = x_mur + (largeur_mur - largeur_fenetre_centrale) / 2
        y_fenetre_centrale = y_mur + (hauteur_mur - hauteur_fenetre_centrale) / 2

        self.canvas.create_rectangle(x_fenetre_centrale, y_fenetre_centrale, x_fenetre_centrale + largeur_fenetre_centrale, y_fenetre_centrale + hauteur_fenetre_centrale, fill="#373334", outline="#373334")
        self.canvas.create_arc(x_fenetre_centrale, y_fenetre_centrale - rayon_arc_fenetre_centrale, x_fenetre_centrale + largeur_fenetre_centrale, y_fenetre_centrale + rayon_arc_fenetre_centrale, start=0, extent=180, fill="#373334", outline="#373334")
    
    def creer_eglise(self, x, y):
        # Base principale de l'église
        largeur_eglise = 100
        hauteur_eglise = 120
        self.canvas.create_rectangle(x, y, x + largeur_eglise, y + hauteur_eglise, fill="#d3d3d3", outline="black", width=2)

        # Trapèze gauche
        self.canvas.create_polygon(
            x - 50, y + 90,
            x, y + 40,
            x, y + 120,
            x - 50, y + 120,
            fill="#d3d3d3", outline="black", width=2
        )

        # Trapèze droit
        self.canvas.create_polygon(
            x + 100, y + 40,
            x + 150, y + 90,
            x + 150, y + 120,
            x + 100, y + 120,
            fill="#d3d3d3", outline="black", width=2
        )

        # Toits inclinés des extensions latérales
        self.canvas.create_polygon(x - 50, y + 90, x - 50, y + 100, x, y + 50, x, y + 40, fill="#A0522D", outline="black", width=2)
        self.canvas.create_polygon(x + 100, y + 40, x + 100, y + 50, x + 150, y + 100, x + 150, y + 90, fill="#A0522D", outline="black", width=2)

        # Toit principal en triangle
        hauteur_toit = 30
        sommet_triangle_x = x + largeur_eglise / 2
        sommet_triangle_y = y - hauteur_toit
        self.canvas.create_polygon(
            x, y,
            x + largeur_eglise, y,
            sommet_triangle_x, sommet_triangle_y,
            fill="#A0522D", outline="black", width=2
        )

        # Croix dorée au sommet du toit
        hauteur_croix = 20
        longueur_barre_croix = 10
        centre_croix_x = sommet_triangle_x
        centre_croix_y = sommet_triangle_y - hauteur_croix
        self.canvas.create_line(centre_croix_x, centre_croix_y, centre_croix_x, sommet_triangle_y, fill="gold", width=3)
        self.canvas.create_line(
            centre_croix_x - longueur_barre_croix / 2, centre_croix_y + hauteur_croix / 4,
            centre_croix_x + longueur_barre_croix / 2, centre_croix_y + hauteur_croix / 4,
            fill="gold", width=3
        )

        # Dimensions et position de la porte
        largeur_porte = 30
        hauteur_porte = 50
        x_porte = x + largeur_eglise / 2 - largeur_porte / 2
        y_porte = y + hauteur_eglise - hauteur_porte
        self.canvas.create_rectangle(x_porte, y_porte, x_porte + largeur_porte, y + hauteur_eglise, fill="#A0522D", outline="#A0522D")
        rayon_arc = largeur_porte / 2
        self.canvas.create_arc(x_porte, y_porte - rayon_arc, x_porte + largeur_porte, y_porte + rayon_arc, start=0, extent=180, fill="#A0522D", outline="#A0522D")
        self.canvas.create_line(x_porte + largeur_porte / 2, y_porte - 15, x_porte + largeur_porte / 2, y + hauteur_eglise, fill="saddlebrown", width=2)

        # Fenêtre ronde au-dessus de la porte
        rayon_fenetre = 15
        centre_fenetre_x = x + largeur_eglise / 2
        centre_fenetre_y = y + 30
        self.canvas.create_oval(
            centre_fenetre_x - rayon_fenetre, centre_fenetre_y - rayon_fenetre,
            centre_fenetre_x + rayon_fenetre, centre_fenetre_y + rayon_fenetre,
            fill="#999999", outline="#999999", width=2
        )

        # Fenêtres latérales dans les trapèzes
        largeur_fenetre_laterale = 20
        hauteur_fenetre_laterale = 20
        self.canvas.create_rectangle(x - 30, y + 90, x - 30 + largeur_fenetre_laterale, y + 90 + hauteur_fenetre_laterale, fill="#999999", outline="#999999", width=2)
        self.canvas.create_rectangle(x + 110, y + 90, x + 110 + largeur_fenetre_laterale, y + 90 + hauteur_fenetre_laterale, fill="#999999", outline="#999999", width=2)

    def creer_puits(self, x, y):
        # Base du puits
        self.canvas.create_rectangle(x - 40, y, x + 40, y + 45, fill="#D2691E", outline="black")
        for i in range(3):
            self.canvas.create_rectangle(x - 28 + i * 20, y + 5, x - 12 + i * 20, y + 20, fill="#FFB366", outline="black")
            self.canvas.create_rectangle(x - 28 + i * 20, y + 25, x - 12 + i * 20, y + 40, fill="#FFB366", outline="black")

        # Colonnes du puits
        self.canvas.create_rectangle(x - 35, y - 50, x - 28, y, fill="#8B4513", outline="black")
        self.canvas.create_rectangle(x + 28, y - 50, x + 35, y, fill="#8B4513", outline="black")

        # Toit du puits avec trois trapèzes
        self.canvas.create_polygon(x - 40, y - 50, x + 40, y - 50, x + 30, y - 65, x - 30, y - 65, fill="#CD853F", outline="black")
        self.canvas.create_polygon(x - 30, y - 65, x + 30, y - 65, x + 20, y - 80, x - 20, y - 80, fill="#CD853F", outline="black")
        self.canvas.create_polygon(x - 20, y - 80, x + 20, y - 80, x + 15, y - 90, x - 15, y - 90, fill="#CD853F", outline="black")

        # Corde et seau
        self.canvas.create_line(x, y - 50, x, y - 20, fill="black", width=2)
        self.canvas.create_rectangle(x - 5, y - 30, x + 5, y - 20, fill="sienna", outline="black")


    def creer_maison_detaillee(self, x, y):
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


    def creer_moulin(self, x, y):
        # Centre du moulin
        centre_x, centre_y = x + 30, y + 100

        # Rayon des cercles du centre
        rayon_externe = 15
        rayon_moyen = 10
        rayon_interne = 5

        # Décalage pour les ailes
        decalage_du_centre = 10  

        # Toit triangulaire
        hauteur_triangle = 60
        largeur_base_triangle = 80
        sommet_triangle_x = centre_x
        sommet_triangle_y = centre_y - 100
        gauche_triangle_x = centre_x - largeur_base_triangle / 2
        gauche_triangle_y = centre_y
        droite_triangle_x = centre_x + largeur_base_triangle / 2
        droite_triangle_y = centre_y

        self.canvas.create_polygon(
            sommet_triangle_x, sommet_triangle_y,
            gauche_triangle_x, gauche_triangle_y,
            droite_triangle_x, droite_triangle_y,
            fill="#8B4513", outline="black", width=2
        )

        # Base rectangulaire du moulin
        hauteur_rectangle = 140
        largeur_rectangle = largeur_base_triangle
        self.canvas.create_rectangle(
            gauche_triangle_x, gauche_triangle_y,
            droite_triangle_x, gauche_triangle_y + hauteur_rectangle,
            fill="gray", outline="black", width=2
        )

        # Porte du moulin
        largeur_porte = 30
        hauteur_porte = 60
        x_porte = centre_x - largeur_porte / 2
        y_porte = gauche_triangle_y + hauteur_rectangle - hauteur_porte
        self.canvas.create_rectangle(
            x_porte, y_porte,
            x_porte + largeur_porte, gauche_triangle_y + hauteur_rectangle,
            fill="#A0522D", outline="black", width=2
        )

        # Planches verticales
        espaces_planches = largeur_porte / 3
        for i in range(1, 3):
            x_planches = x_porte + i * espaces_planches
            self.canvas.create_line(x_planches, y_porte, x_planches, gauche_triangle_y + hauteur_rectangle, fill="black")

        # Barres horizontales
        self.canvas.create_rectangle(
            x_porte, y_porte + 15,
            x_porte + largeur_porte, y_porte + 20,
            fill="#8B4513", outline="black"
        )
        self.canvas.create_rectangle(
            x_porte, gauche_triangle_y + hauteur_rectangle - 20,
            x_porte + largeur_porte, gauche_triangle_y + hauteur_rectangle - 15,
            fill="#8B4513", outline="black"
        )

        # Cercles concentriques au centre
        self.canvas.create_oval(
            centre_x - rayon_externe, centre_y - rayon_externe,
            centre_x + rayon_externe, centre_y + rayon_externe,
            fill="saddlebrown", outline="black", width=2
        )
        self.canvas.create_oval(
            centre_x - rayon_moyen, centre_y - rayon_moyen,
            centre_x + rayon_moyen, centre_y + rayon_moyen,
            fill="dimgray", outline="black", width=2
        )
        self.canvas.create_oval(
            centre_x - rayon_interne, centre_y - rayon_interne,
            centre_x + rayon_interne, centre_y + rayon_interne,
            fill="brown", outline="black", width=2
        )

        # Ailes du moulin
        def dessiner_aile(angle):
            longueur_aile = 60
            largeur_aile = 10
            segments = 3

            fin_x = centre_x + (rayon_externe + longueur_aile) * math.cos(angle)
            fin_y = centre_y + (rayon_externe + longueur_aile) * math.sin(angle)
            self.canvas.create_line(centre_x, centre_y, fin_x, fin_y, fill="#724f3c", width=4)

            for i in range(segments):
                debut_x = centre_x + (rayon_externe + decalage_du_centre + i * (longueur_aile / segments)) * math.cos(angle)
                debut_y = centre_y + (rayon_externe + decalage_du_centre + i * (longueur_aile / segments)) * math.sin(angle)
                fin_segment_x = centre_x + (rayon_externe + decalage_du_centre + (i + 1) * (longueur_aile / segments)) * math.cos(angle)
                fin_segment_y = centre_y + (rayon_externe + decalage_du_centre + (i + 1) * (longueur_aile / segments)) * math.sin(angle)

                decalage_x = largeur_aile * math.cos(angle + math.pi / 2)
                decalage_y = largeur_aile * math.sin(angle + math.pi / 2)

                self.canvas.create_polygon(
                    debut_x - decalage_x, debut_y - decalage_y,
                    debut_x + decalage_x, debut_y + decalage_y,
                    fin_segment_x + decalage_x, fin_segment_y + decalage_y,
                    fin_segment_x - decalage_x, fin_segment_y - decalage_y,
                    outline="#875638", fill="", width=2
                )

        for i in range(4):
            dessiner_aile(math.pi / 6 + i * math.pi / 2)



    def obtenir_bounding_box_element(self, x, y, type_element):
        """
        Retourne les limites exactes (bounding box) d'un élément à partir de sa position (x, y).
        Permet des vérifications comme les collisions.
        """
        if type_element == "arbre":
            taille_feuillage = 30
            largeur_tronc = 10
            hauteur_tronc = 20

            gauche = x - taille_feuillage // 2 + 13
            haut = y - taille_feuillage + 20
            droite = x + taille_feuillage // 2 + 13
            bas = y + hauteur_tronc + taille_feuillage - 10
            return (gauche, haut, droite, bas)

        elif type_element == "village":
            gauche = x - 8
            haut = y - 30
            droite = x + 68
            bas = y + 45
            return (gauche, haut, droite, bas)

        elif type_element == "montagne":
            taille = 40
            gauche = x
            haut = y
            droite = x + 2 * taille
            bas = y + taille
            return (gauche, haut, droite, bas)

        else:
            print(f"Erreur : type d'élément inconnu '{type_element}'.")
            return None


