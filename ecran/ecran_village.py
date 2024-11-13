import tkinter as tk
import random
from element.construction import ElementBuilder  # Assurez-vous que ce chemin est correct
from element.personne import Personne, Paysan, Roturier, Artisan, Ecclesiastique  # Importer les classes de personnages
from element.ressources1 import Ressources1
class Village:
    def __init__(self, root, village_name="Village Médiéval"):
        
        # Création de la fenêtre du village
        self.window = tk.Toplevel(root)
        self.window.title(f"Gestion de {village_name}")
        self.window.geometry("1450x750")
        self.window.config(bg="wheat")

        # Frame principale qui contient toutes les autres frames et le canvas
        frame_principale = tk.Frame(self.window, bg="wheat")
        frame_principale.pack(fill="both", expand=True)

        # Cadre bleu foncé en haut pour afficher les moyennes
        self.frame_haut = tk.Frame(frame_principale, bg="#43a7c8", height=50)
        self.frame_haut.pack(side="top", fill="x")

        # Label pour afficher les moyennes et le nombre total d'habitants
        self.info_village_label = tk.Label(self.frame_haut, text="", bg="#43a7c8", fg="white", font=("Arial", 12), anchor="w")
        self.info_village_label.pack(fill="both", padx=10)

        # Canvas pour dessiner le village
        self.largeur = 1450
        self.hauteur = 600  # Hauteur ajustée pour prendre en compte les cadres en haut et en bas
        self.canvas = tk.Canvas(frame_principale, width=self.largeur, height=self.hauteur, bg="lightblue")
        self.canvas.pack(fill="both", expand=True)
        
        # Créer le constructeur d'éléments pour dessiner le village
        self.builder = ElementBuilder(self.canvas)
        
        # Dessiner les éléments du village
        self.create_village_elements()

        # Cadre bleu foncé en bas pour les actions et informations
        frame_bas = tk.Frame(frame_principale, bg="#43a7c8", height=100)
        frame_bas.pack(side="bottom", fill="x")

        # Cadre d'informations des personnages à gauche
        self.info_frame = tk.Frame(frame_bas, bg="white", width=300, height=100)
        self.info_frame.pack(side="left", fill="y", padx=10, pady=10)

        # Label pour afficher les informations du personnage
        self.info_label = tk.Label(self.info_frame, text="Informations du personnage", bg="white", fg="black", font=("Arial", 10), anchor="nw", justify="left")
        self.info_label.pack(fill="both", expand=True, padx=5, pady=5)

        # Cadre pour les boutons d'action à droite
        self.action_frame = tk.Frame(frame_bas, bg="#43a7c8", height=100)
        self.action_frame.pack(side="right", fill="y", padx=10, pady=10)

        # Créer les boutons d'action dans le cadre de droite
        self.create_action_buttons(self.action_frame)
        
        # Initialiser la liste des personnages
        self.personnages = []
        self.ressources = Ressources1()
        # Créer les personnages
        self.creer_personnages()

        # Calculer et afficher les moyennes initiales
        self.calculer_moyennes()
        # Exemple d'accès correct
        personne = Personne()
        print(personne.ressources)  # Accès via l'instance 'personne', pas via 'Personne'


    def create_action_buttons(self, parent_frame):
        """Crée les boutons d'action dans le panneau de droite."""
        btn_collect_resources = tk.Button(parent_frame, text="Collecter Ressources", command=self.collect_resources)
        btn_collect_resources.pack(padx=10, pady=5)

        btn_show_roturiers_info = tk.Button(parent_frame, text="Afficher Infos Roturiers", command=self.show_roturiers_info)
        btn_show_roturiers_info.pack(padx=10, pady=5)

        btn_imposer_impots = tk.Button(parent_frame, text="Imposer Impôts", command=self.imposer_impots)
        btn_imposer_impots.pack(padx=10, pady=5)

    def create_village_elements(self):
        # Puits au centre
        self.builder.create_well(self.largeur / 2, self.hauteur / 2 + 50)

        # Château dans le coin gauche
        self.builder.create_castle(75, 230)  # Taille réduite dans ElementBuilder

        # Église dans le coin droit
        self.builder.create_church(1250, 100)

        # Maisons autour du puits pour une disposition harmonieuse
        self.builder.create_detailed_house(500, 100)  # Maison en bas du puits
        self.builder.create_detailed_house(610, 100)  # Maison en haut du puits

        # Moulin en haut à gauche pour une meilleure visibilité
        self.builder.create_mill(125, 350)

    def creer_personnages(self):
        """Crée et positionne les personnages dans le village."""
        for i in range(5):
            # Crée des personnages de différents statuts avec des noms uniques
            paysan = Paysan(self.canvas, nom=f"Paysan {i}")
            roturier = Roturier(self.canvas, nom=f"Roturier {i}")
            artisan = Artisan(self.canvas, nom=f"Artisan {i}")
            ecclesiastique = Ecclesiastique(self.canvas, nom=f"Ecclésiastique {i}")
            
            # Ajouter les personnages à la liste
            self.personnages.extend([paysan, roturier, artisan, ecclesiastique])
        
        # Positionner et dessiner chaque personnage
        for personnage in self.personnages:
            self.ressources.ajouter_habitant(Personne.ressources, Personne.argent, Personne.humeur)
            x, y = random.randint(100, 1300), random.randint(100, 500)  # Position aléatoire
            personnage_obj = personnage.dessiner(x, y)  # Dessiner le personnage
            # Lier l'événement de clic à chaque personnage pour afficher ses informations
            self.canvas.tag_bind(personnage_obj["head"], "<Button-1>", lambda e, p=personnage: self.afficher_infos(p))

    def calculer_moyennes(self):
        """Calcule les moyennes des ressources, de l'argent et de l'humeur, et met à jour l'affichage."""
        total_ressources = sum(p.ressources for p in self.personnages)
        total_argent = sum(p.argent for p in self.personnages)
        total_humeur = sum(p.humeur for p in self.personnages)
        total_habitants = len(self.personnages)
        
        if total_habitants > 0:
            moyenne_ressources = total_ressources / total_habitants
            moyenne_argent = total_argent / total_habitants
            moyenne_humeur = total_humeur / total_habitants
        else:
            moyenne_ressources = moyenne_argent = moyenne_humeur = 0

        # Mettre à jour le texte du label dans le cadre supérieur
        self.info_village_label.config(
            text=(
                f"Total Habitants: {total_habitants} | "
                f"Moyenne Ressources: {moyenne_ressources:.2f} | "
                f"Moyenne Argent: {moyenne_argent:.2f} | "
                f"Moyenne Humeur: {moyenne_humeur:.2f}"
            )
        )

    def afficher_infos(self, personnage):
        """Affiche les informations du personnage sélectionné dans le cadre d'infos."""
        infos = (
            f"Nom: {personnage.nom}\n"
            f"Statut: {personnage.statut}\n"
            f"Âge: {personnage.age}/{personnage.esperance_vie}\n"
            f"Ressources: {personnage.ressources}\n"
            f"Argent: {personnage.argent}\n"
            f"Humeur: {personnage.humeur}"
        )
        # Mettre à jour le texte du label avec les informations
        self.info_label.config(text=infos)

    def collect_resources(self):
        """Action pour collecter les ressources des roturiers."""
        for personnage in self.personnages:
            personnage.ressources += 10  # Collecter des ressources (exemple)
        self.calculer_moyennes()  # Mettre à jour les moyennes après la collecte

    def show_roturiers_info(self):
        """Affiche les informations des roturiers dans la console."""
        for personnage in self.personnages:
            if isinstance(personnage, Roturier):
                personnage.afficher_infos()

    def imposer_impots(self):
        """Impose des impôts aux roturiers."""
        for personnage in self.personnages:
            if isinstance(personnage, Roturier):
                taxe = min(personnage.ressources, 5)  # Impôt de 5 unités de ressources
                personnage.ressources -= taxe
        self.calculer_moyennes()  # Mettre à jour les moyennes après l'imposition

    def afficher_statistiques_village(self):
        stats = self.ressources.obtenir_statistiques()

        #self.create_houses()
        #self.create_castle()
        #self.create_market()
        #self.create_fields()
        """self.paysans = []
        for _ in range(3):  # Ajouter trois paysans
            paysan = self.create_paysan()
            self.paysans.append(paysan)
            self.animate_paysan(paysan)"""


    


        
    

    """def create_houses(self):
        # Dessin de maisons autour du puits
        positions = [(200, 250), (500, 250), (200, 500), (500, 500)]
        for x, y in positions:
            self.canvas.create_rectangle(x, y, x + 60, y + 60, fill="saddlebrown", outline="black")
            self.canvas.create_polygon(x, y, x + 30, y - 30, x + 60, y, fill="peru", outline="black")"""

    """def create_castle(self):
        # Dessin du château en haut du village
        x, y = 350, 75
        self.canvas.create_rectangle(x - 50, y, x + 50, y + 80, fill="gray", outline="black")
        self.canvas.create_rectangle(x - 60, y - 20, x - 30, y, fill="dimgray", outline="black")
        self.canvas.create_rectangle(x + 30, y - 20, x + 60, y, fill="dimgray", outline="black")
        self.canvas.create_line(x, y - 20, x, y - 40, fill="black", width=2)
        self.canvas.create_polygon(x, y - 40, x + 20, y - 30, x, y - 20, fill="red", outline="black")"""

    """def create_market(self,x,y):
        # Dessin du marché à gauche
        x, y = 100, 600
        self.canvas.create_rectangle(x, y, x + 80, y + 40, fill="peru", outline="black")
        self.canvas.create_polygon(x, y, x + 40, y - 30, x + 80, y, fill="brown", outline="black")
        self.canvas.create_line(x + 20, y, x + 20, y + 40, fill="black", width=2)
        self.canvas.create_line(x + 60, y, x + 60, y + 40, fill="black", width=2)"""

    """def create_fields(self):
        # Dessin des champs à droite
        x, y = 550, 600
        self.canvas.create_rectangle(x, y, x + 100, y + 40, fill="darkgreen", outline="black")
        for i in range(0, 100, 10):
            self.canvas.create_line(x + i, y, x + i, y + 40, fill="black")"""



    

    """def create_mill(self, x, y):
        # Base du moulin
        self.canvas.create_rectangle(x, y, x + 60, y + 100, fill="lightgray", outline="black")

        # Toit du moulin
        self.canvas.create_polygon(x - 10, y, x + 30, y - 40, x + 70, y, fill="#5e3e25", outline="black")
        self.canvas.create_polygon(x - 1, y, x + 30, y - 20, x + 61, y, fill="#432a14")

        # Fenêtre du moulin
        self.canvas.create_rectangle(x + 20, y + 30, x + 40, y + 50, fill="#a27151", outline="black")

        # Ailes du moulin (quatre bras diagonaux)
        center_x, center_y = x + 30, y + 30  # Centre de la croix du moulin

        # Aile en haut à gauche
        self.canvas.create_line(center_x, center_y, center_x - 40, center_y - 40, fill="brown", width=2)
        for i in range(1, 4):
            self.canvas.create_line(center_x - 10 * i, center_y - 10 * i, center_x - 40, center_y - 40, fill="brown", width=1)

        # Aile en haut à droite
        self.canvas.create_line(center_x, center_y, center_x + 40, center_y - 40, fill="brown", width=2)
        for i in range(1, 4):
            self.canvas.create_line(center_x + 10 * i, center_y - 10 * i, center_x + 40, center_y - 40, fill="brown", width=1)

        # Aile en bas à gauche
        self.canvas.create_line(center_x, center_y, center_x - 40, center_y + 40, fill="brown", width=2)
        for i in range(1, 4):
            self.canvas.create_line(center_x - 10 * i, center_y + 10 * i, center_x - 40, center_y + 40, fill="brown", width=1)

        # Aile en bas à droite
        self.canvas.create_line(center_x, center_y, center_x + 40, center_y + 40, fill="brown", width=2)
        for i in range(1, 4):
            self.canvas.create_line(center_x + 10 * i, center_y + 10 * i, center_x + 40, center_y + 40, fill="brown", width=1)"""
    
    """def create_paysan(self, categorie):
            # Création d'un cercle pour représenter un paysan
            x, y = random.randint(100, 600), random.randint(100, 600)

            # Tête du paysan (cercle)
            head = self.canvas.create_oval(x, y, x + 10, y + 10, fill="tan", outline="black")

            # Corps du paysan (rectangle)
            body = self.canvas.create_rectangle(x - 2, y + 10, x + 12, y + 25, fill=categorie, outline="black")

            # Bras du paysan (deux petits rectangles pour chaque bras)
            left_arm = self.canvas.create_rectangle(x - 5, y + 12, x, y + 20, fill="tan", outline="black")
            right_arm = self.canvas.create_rectangle(x + 10, y + 12, x + 15, y + 20, fill="tan", outline="black")

            # Jambes du paysan (deux rectangles pour chaque jambe)
            left_leg = self.canvas.create_rectangle(x + 1, y + 25, x + 4, y + 35, fill="brown", outline="black")
            right_leg = self.canvas.create_rectangle(x + 6, y + 25, x + 9, y + 35, fill="brown", outline="black")

            # Regrouper les parties du paysan en un dictionnaire pour faciliter la manipulation
            paysan = {
                "head": head,
                "body": body,
                "left_arm": left_arm,
                "right_arm": right_arm,
                "left_leg": left_leg,
                "right_leg": right_leg
            }

            return paysan
    def animate_paysan(self, paysan):
        # Animation du déplacement du paysan
        def move():
            dx, dy = random.choice([-1, 1]), random.choice([-1, 1])  # Mouvement aléatoire

            # Déplacer chaque partie du paysan
            for part in paysan.values():
                self.canvas.move(part, dx, dy)

            # Obtenir les coordonnées actuelles de la tête pour vérifier les limites
            x0, y0, x1, y1 = self.canvas.coords(paysan["head"])

            # Si le paysan sort de la zone du village, inverser la direction
            if x0 <= 0 or x1 >= 700:
                dx = -dx
            if y0 <= 0 or y1 >= 700:
                dy = -dy

            # Re-programmer le mouvement
            self.window.after(50, move)

        move()"""