import tkinter as tk
from element.construction import ElementBuilder
import random
from PIL import Image, ImageTk
from tkinter import Label
from tkinter.ttk import Style
from element.tooltip import Tooltip
from element.personne import Ecclesiastique


class Village:
    def __init__(self, root, village_name="Village Médiéval", emplacements=None, on_close=None, gestionnaire_villages=None,  id_village=None):
        self.window = tk.Toplevel(root)
        self.root = root
        self.gestionnaire_villages = gestionnaire_villages 
        self.window.title(f"Gestion de {village_name}")
        self.window.geometry("1450x750")
        self.window.config(bg="wheat")
        self.id_village = id_village
        self.on_close = on_close  # Callback pour signaler la fermeture
        self.emplacements = emplacements  # Emplacements sauvegardés ou générés
        self.image_ressources = None
        self.image_argent = None
        self.image_humeur = None
        self.image_personnes = None
        self.image_action_icons = {}  # Dictionnaire pour stocker les icônes des actions
        self.window.title(village_name)
        self.soldat_images = {} 
        
        # Gérer la fermeture de la fenêtre
        self.window.protocol("WM_DELETE_WINDOW", self.fermer_village)
        
        # Créer les cadres principaux
        self.frame_principale = tk.Frame(self.window)
        self.frame_principale.pack(fill="both", expand=True)
        image_ressources_path = "images/ressources.png"
        image_argent_path = "images/argent.png"
        image_humeur_path = "images/humeur.png"
        image_personnes_path = "images/personnes.png"
        image_soldats_path = "images/soldats.png"
        image_richesse_path = "images/richesse.png"
        image_width = 50  
        image_height = 50  
        self.image_ressources = self._creer_image(image_ressources_path, image_width, image_height, master=self.frame_principale)
        self.image_argent = self._creer_image(image_argent_path, image_width, image_height, master=self.frame_principale)
        self.image_humeur = self._creer_image(image_humeur_path, image_width, image_height, master=self.frame_principale)
        self.image_personnes = self._creer_image(image_personnes_path, image_width, image_height, master=self.frame_principale)
        self.image_soldats = self._creer_image(image_soldats_path, image_width, image_height, master=self.frame_principale)
        self.image_richesse = self._creer_image(image_richesse_path, image_width, image_height, master=self.frame_principale)
        # Charger les icônes pour les actions
        self.image_action_icons = {
            "immigration": self._creer_image("images/immigration.png", image_width, image_height, master=self.frame_principale),
            "eglise": self._creer_image("images/eglise.png", image_width, image_height, master=self.frame_principale),
            "vassal": self._creer_image("images/vassal.png", image_width, image_height, master=self.frame_principale),
            "guerre": self._creer_image("images/guerre.png", image_width, image_height, master=self.frame_principale)
            #"soldats": self._creer_image("images/acheter_soldats.png", image_width, image_height, master=self.frame_principale)
        }
        # Cadre en haut pour les informations
        self.frame_haut = tk.Frame(self.frame_principale, bg="#43a7c8", height=50)
        self.frame_haut.pack(side="top", fill="x")

        # Canvas pour dessiner le village
        self.largeur = 1450
        self.hauteur = 600
        self.canvas = tk.Canvas(self.frame_principale, width=self.largeur, height=self.hauteur, bg="lightblue")
        self.canvas.pack(fill="both", expand=True)

        self.frame_bas = tk.Frame(self.frame_principale, bg="#43a7c8", height=150) 
        self.frame_bas.pack(side="bottom", fill="x")

        # Ajouter un bouton menu dans le coin supérieur droit du cadre bas
        bouton_menu = tk.Button(self.frame_principale, text="Menu", command=self.ouvrir_menu, bg="#43a7c8", fg="white", font=("Arial", 12, "bold"))
        bouton_menu.place(relx=0.99, rely=0.832, anchor="ne")

        # Ajouter un cadre pour les actions en bas avec des boutons horizontaux
        self.frame_actions = tk.Frame(self.frame_bas, bg="#43a7c8")
        self.frame_actions.pack(side="bottom", fill="x", padx=10, pady=10)
        #self.frame_notification = tk.Frame(self.frame_principale, bg="black", height=100)
        #self.frame_notification.pack(side="top", fill="x")

        # Label pour afficher les notifications
        #self.notification_label = tk.Label(self.frame_notification,text="Coucou",bg="black",fg="white",font=("Arial", 12, "bold"),anchor="center")
        #self.notification_label.pack(fill="both", padx=10, pady=5)
        #self.notification_label.lower()  # Cachez-le par défaut
        # Ajouter les boutons d'actions
        self.ajouter_boutons_actions()

        # Créateur d'éléments
        self.builder = ElementBuilder(self.canvas)
        
        # Dessiner les éléments du village
        self.create_village_elements()
    def ouvrir_menu(self):
        """Ouvre une fenêtre de menu avec des options d'action."""
        menu_window = tk.Toplevel(self.window)
        menu_window.title("Menu")
        menu_window.geometry("400x400")
        menu_window.config(bg="#43a7c8")

        tk.Label(menu_window, text="Options de Menu", bg="#43a7c8", fg="black", font=("Arial", 14, "bold")).pack(pady=20)

        # Boutons dans le menu
        tk.Button(menu_window, text="Afficher Infos Personnes", bg="lightblue",command=self.ouvrir_infos_personnes, width=20, height=2).pack(pady=10)
        tk.Button(menu_window, text="Afficher Infos Soldats", bg="lightblue",command=self.ouvrir_infos_soldats, width=20, height=2).pack(pady=10)
        tk.Button(menu_window, text="Sauvegarder la partie", bg="lightblue",command=self.sauvgarder, width=20, height=2).pack(pady=10)
        tk.Button(menu_window, text="Retourner au Fief", bg="lightblue",command=self.fermer_village, width=20, height=2).pack(pady=10)
    def sauvgarder(self):
        pass
    def ajouter_boutons_actions(self):
        """Ajoute des boutons d'actions avec des icônes et des info-bulles."""
        actions = [
            ("Immigration", "immigration", self.action_immigration),
            ("Construire une église", "eglise", self.action_construire_eglise),
            ("vassal", "vassal", self.action_vassaliser),
            ("Prélèvement d'impôt", "imposer", self.action_imposer),
            ("Déclarer la guerre", "guerre", self.action_guerre)
            #("Acheter des soldats", "soldats", self.acheter_soldats)
        ]

        for text, icon_key, command in actions:
            icon = self.image_action_icons.get(icon_key)
            if icon:
                bouton = tk.Button(self.frame_actions, image=icon, command=command, bg="#43a7c8", relief="flat")
                bouton.image = icon  # Empêche le garbage collection
                bouton.pack(side="right", padx=10, pady=10)
                Tooltip(bouton, text=text)
    def sauvegarder_batiment(self, type_batiment, x, y):
        """Sauvegarde dynamiquement la position d'un bâtiment."""
        if self.emplacements is not None:
            self.emplacements[type_batiment] = (x, y)
    def action_immigration(self):
        """Action pour l'immigration."""
        print("Action: Immigration")
    def acheter_soldats(self):
        print("Action: Acheter soldats")
    def action_construire_eglise(self): 
        """Permet à l'utilisateur de choisir un emplacement pour l'église."""
        if "church" in self.emplacements and self.emplacements["church"] is not None:
            self.afficher_notification("Vous ne pouvez construire qu'une seule église.")
            return

        self.afficher_notification("Cliquez sur le canvas pour placer l'église.")

        def on_canvas_click(event):
            if "church" in self.emplacements and self.emplacements["church"] is not None:
                self.afficher_notification("Vous ne pouvez construire qu'une seule église.")
                return

            x, y = event.x, event.y
            self.builder.create_church(x, y)  # Place l'église à l'emplacement cliqué
            self.sauvegarder_batiment("church", x, y)
            self.afficher_notification(f"Église construite à ({x}, {y})")

            # Ajouter un Ecclésiastique au village
            nouvel_ecclesiastique = Ecclesiastique(
                self.canvas,
                nom="Père Jean"  # Exemple de nom, à générer dynamiquement si besoin
            )
            nouvel_ecclesiastique.dessiner(x + 80, y + 100)  # Dessiner à côté de l'église
            self.gestionnaire_villages.personnages[self.id_village].append(nouvel_ecclesiastique)
            # Mettre à jour les informations affichées
            moyennes = self.gestionnaire_villages.calculer_moyennes_village(self.id_village)
            total_personnes = len(self.gestionnaire_villages.personnages[self.id_village])
            details_personnes = self.gestionnaire_villages.obtenir_details_personnages(self.id_village)

            self.afficher_informations_village(moyennes, total_personnes, details_personnes, self.window.title(), self.gestionnaire_villages.soldats, self.gestionnaire_villages.richesse)
            self.afficher_notification("Un nouvel Ecclésiastique a rejoint le village !")
            self.canvas.unbind("<Button-1>")  # Désactiver le mode construction

        self.canvas.bind("<Button-1>", on_canvas_click)

    def action_vassaliser(self):
        """Action pour vassaliser."""
        print("Action: Vassaliser")

    def action_imposer(self):
        """Action pour le prélèvement d'impôt."""
        print("Action: Prélèvement d'impôt")

    def action_guerre(self):
        """Action pour déclarer la guerre."""
        print("Action: Déclarer la guerre")
    def afficher_notification(self, message, duree=3000):
        """Affiche une notification temporaire au centre du canvas."""
        x_centre = self.canvas.winfo_width() // 2
        y_centre = 40  # Position verticale juste sous le cadre supérieur

        # Si une notification existe déjà, supprimez-la
        if hasattr(self, 'canvas_notification'):
            self.canvas.delete(self.canvas_notification)

        # Créez la nouvelle notification
        self.canvas_notification = self.canvas.create_text(
            x_centre, y_centre, 
            text=message, 
            fill="black", 
            font=("Arial", 12, "bold"),
            tags="notification"
        )

        # Planifiez la suppression de la notification après une durée
        self.window.after(duree, self.masquer_notification)

    def masquer_notification(self):
        """Supprime la notification du canvas."""
        if hasattr(self, 'canvas_notification'):
            self.canvas.delete(self.canvas_notification)
            del self.canvas_notification
    def dessiner_personnage_canvas(self, canvas, personnage):
        """Dessine un personnage dans un petit canvas."""
        x, y = 10, 10
        # Tête
        canvas.create_oval(x, y, x + 10, y + 10, fill="tan", outline="black")
        # Corps
        canvas.create_rectangle(x - 2, y + 10, x + 12, y + 25, fill=personnage.couleur_vetement, outline="black")
        # Bras
        canvas.create_rectangle(x - 5, y + 12, x, y + 20, fill="tan", outline="black")
        canvas.create_rectangle(x + 10, y + 12, x + 15, y + 20, fill="tan", outline="black")
        # Jambes
        canvas.create_rectangle(x + 1, y + 25, x + 4, y + 35, fill="brown", outline="black")
        canvas.create_rectangle(x + 6, y + 25, x + 9, y + 35, fill="brown", outline="black")

    def ouvrir_infos_soldats(self):
        """Ouvre une fenêtre pop-up pour afficher les informations des soldats."""
        from ecran.ecran_jeu import soldats_possedes

        # Créer une nouvelle fenêtre
        popup = tk.Toplevel(self.root)
        popup.title("Informations des Soldats")
        popup.geometry("260x275")
        popup.config(bg="#43a7c8")
        popup.resizable(width=False, height=False)

        # Ajouter un cadre principal pour contenir le Canvas et la barre de défilement
        frame_principal = tk.Frame(popup, bg="white")
        frame_principal.pack(fill="both", expand=True)

        # Ajouter un Canvas et une barre de défilement verticale
        canvas = tk.Canvas(frame_principal, bg="lightblue", highlightthickness=0)
        scrollbar = tk.Scrollbar(frame_principal, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#43a7c8")

        # Configurer la région défilable
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Placement du canvas et de la scrollbar
        canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        # Configurer le redimensionnement
        frame_principal.grid_rowconfigure(0, weight=1)
        frame_principal.grid_columnconfigure(0, weight=1)

        # Lier le défilement avec la molette
        def on_mouse_wheel(event):
            canvas.yview_scroll(-1 * (event.delta // 120), "units")

        popup.bind("<MouseWheel>", on_mouse_wheel)
        canvas.bind("<MouseWheel>", on_mouse_wheel)

        # Définir les soldats et leurs informations
        soldats = [
            {"nom": "Écuyer", "image": "images/Écuyer.png"},
            {"nom": "Piquier", "image": "images/Piquier.png"},
            {"nom": "Chevalier", "image": "images/Chevalier.png"},
            {"nom": "Halberdier", "image": "images/Halberdier.png"},
        ]

        # Variables pour suivre les quantités
        quantite_vars = {soldat["nom"]: tk.StringVar(value=str(soldats_possedes.get(soldat["nom"], 0))) for soldat in soldats}

        # Méthode pour ajouter les informations d'un soldat
        def ajouter_soldat(nom, image_path):
            """Ajoute les informations d'un soldat dans le cadre défilant."""
            frame_soldat = tk.Frame(scrollable_frame, bg="lightblue", relief="raised", borderwidth=2)
            frame_soldat.pack(fill="x", padx=10, pady=5)

            # Charger l'image
            image = Image.open(image_path)
            image = image.resize((50, 50), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(image, master=frame_soldat)

            label_image = tk.Label(frame_soldat, image=photo, bg="lightblue")
            label_image.image = photo
            label_image.pack(side="left", padx=10)

            # Ajouter le nom et la quantité
            label_nom = tk.Label(frame_soldat, text=nom, bg="lightblue", font=("Arial", 12, "bold"))
            label_nom.pack(side="left", padx=10)

            label_quantite = tk.Label(frame_soldat, textvariable=quantite_vars[nom], bg="lightblue", font=("Arial", 10))
            label_quantite.pack(side="right", padx=10)

        # Charger les informations des soldats
        for soldat in soldats:
            nom = soldat["nom"]
            image_path = soldat["image"]
            ajouter_soldat(nom, image_path)

        # Mettre à jour la région défilable
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    



    def ouvrir_infos_personnes(self):
        """Ouvre une fenêtre pop-up pour afficher les informations des personnes avec un design amélioré."""

        # Créer une nouvelle fenêtre
        popup = tk.Toplevel(self.root)
        popup.title("Informations des Personnes")
        popup.geometry("260x500")
        popup.config(bg="#43a7c8")
        popup.resizable(width=False, height=False)
        # Ajouter un cadre principal pour contenir le Canvas et la barre de défilement
        frame_principal = tk.Frame(popup, bg="white")
        frame_principal.pack(fill="both", expand=True)

        # Ajouter un Canvas et une barre de défilement verticale
        canvas = tk.Canvas(frame_principal, bg="lightblue", highlightthickness=0)
        scrollbar = tk.Scrollbar(frame_principal, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#43a7c8")

        # Configurer la région défilable
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Placement du canvas et de la scrollbar
        canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        # Configurer le redimensionnement
        frame_principal.grid_rowconfigure(0, weight=1)
        frame_principal.grid_columnconfigure(0, weight=1)
        # Lier le défilement avec la molette
        def on_mouse_wheel(event):
            canvas.yview_scroll(-1 * (event.delta // 120), "units")

        popup.bind("<MouseWheel>", on_mouse_wheel)
        canvas.bind("<MouseWheel>", on_mouse_wheel)
        # Ajouter les informations des personnes sous forme de cartes
        village_id = next((vid for vid, v in self.gestionnaire_villages.villages.items() if v == self), None)
        if village_id is not None:
            personnes = self.gestionnaire_villages.personnages[village_id]

            for personne in personnes:
                # Créer une carte pour chaque personne
                card = tk.Frame(scrollable_frame, bg="lightblue", relief="raised", borderwidth=2)
                card.pack(fill="x", padx=10, pady=5)
                # Canvas pour dessiner le personnage
                personnage_canvas = tk.Canvas(card, width=50, height=70, bg="lightblue", highlightthickness=0)
                personnage_canvas.pack(side="right", padx=10)

                # Dessiner le personnage
                self.dessiner_personnage_canvas(personnage_canvas, personne)

                # Informations sur la personne
                info_frame = tk.Frame(card, bg="lightblue")
                info_frame.pack(side="left", fill="x", expand=True, padx=10)
                # Afficher les informations de la personne dans la carte
                tk.Label(card, text=f"Nom: {personne.nom}", bg="lightblue", font=("Arial", 12, "bold"), anchor="w").pack(fill="x", padx=5, pady=2)
                tk.Label(card, text=f"Statut: {personne.statut}", bg="lightblue", anchor="w").pack(fill="x", padx=5)
                tk.Label(card, text=f"Âge: {personne.age}/{personne.esperance_vie}", bg="lightblue", anchor="w").pack(fill="x", padx=5)
                tk.Label(card, text=f"Ressources: {personne.ressources}", bg="lightblue", anchor="w").pack(fill="x", padx=5)
                tk.Label(card, text=f"Argent: {personne.argent}", bg="lightblue", anchor="w").pack(fill="x", padx=5)
                tk.Label(card, text=f"Humeur: {personne.humeur}", bg="lightblue", anchor="w").pack(fill="x", padx=5)
        else:
            tk.Label(
                scrollable_frame,
                text="Aucune information disponible.",
                bg="white",
                fg="red",
                font=("Arial", 12)
            ).pack(anchor="center", pady=20)

        # Mettre à jour la région défilable
        scrollable_frame.bind("<Configure>",lambda e: canvas.configure(scrollregion=canvas.bbox("all")))



    def create_village_elements(self):
        
        # Puits au centre
        self.builder.create_well(self.largeur / 2, self.hauteur / 2 + 50)

        # Château dans le coin gauche
        self.builder.create_castle(75, 230)  # Taille réduite dans ElementBuilder

        # Église dans le coin droit
        #self.builder.create_church(1250, 100)
        if "church" in self.emplacements:
            x, y = self.emplacements["church"]
            self.builder.create_church(x, y)
        # Maisons autour du puits pour une disposition harmonieuse
        self.builder.create_detailed_house(500, 100)  
        self.builder.create_detailed_house(610, 100)  

        # Moulin en haut à gauche pour une meilleure visibilité
        self.builder.create_mill(125, 350)
    
    def _creer_image(self,image_path: str, width: int = None, height: int = None, master=None):
        """
        Charge une image, la redimensionne et la convertit en objet ImageTk.PhotoImage.

        :param image_path: Chemin vers le fichier image.
        :param width: Largeur souhaitée de l'image.
        :param height: Hauteur souhaitée de l'image.
        :param master: Widget parent (optionnel).
        :return: ImageTk.PhotoImage ou None en cas d'erreur.
        """
        try:
            pil_image = Image.open(image_path)
            pil_image = pil_image.resize((width, height), Image.LANCZOS)
            tk_image = ImageTk.PhotoImage(pil_image, master=master)
            return tk_image
        except Exception as e:
            print(f"Erreur lors du chargement de l'image '{image_path}': {e}")
            return None

    def afficher_informations_village(self, moyennes, total_personnes, details_personnes, nom_village, soldats, richesse):
        """Affiche les moyennes et le nombre de personnes avec des icônes et des info-bulles."""

        # Supprimer les widgets existants pour actualiser les informations
        for widget in self.frame_haut.winfo_children():
            widget.destroy()

        tk.Label(self.frame_haut, text=f"Village : {nom_village}", bg="#43a7c8", fg="white", font=("Arial", 14, "bold")).pack(side="left", padx=10)        # Affichage des personnes
        personnes_label = tk.Label(self.frame_haut, image=self.image_personnes, bg="#43a7c8")
        personnes_label.pack(side="left", padx=5)
        Tooltip(personnes_label, text=details_personnes)  # Ajouter une info-bulle pour les personnes

        personnes_count_label = tk.Label(self.frame_haut, text=total_personnes, bg="#43a7c8", fg="white", font=("Arial", 10,"bold"))
        personnes_count_label.pack(side="left")

        # Affichage des ressources moyennes
        ressources_label = tk.Label(self.frame_haut, image=self.image_ressources, bg="#43a7c8")
        ressources_label.pack(side="left", padx=5)
        Tooltip(ressources_label, text="Ressources")  # Ajouter une info-bulle pour les ressources

        ressources_value_label = tk.Label(self.frame_haut, text=f"{moyennes['ressources']:.2f}", bg="#43a7c8", fg="white", font=("Arial", 10,"bold"))
        ressources_value_label.pack(side="left")

        # Affichage de l'argent moyen
        argent_label = tk.Label(self.frame_haut, image=self.image_argent, bg="#43a7c8")
        argent_label.pack(side="left", padx=5)
        Tooltip(argent_label, text="Argent")  # Ajouter une info-bulle pour l'argent

        argent_value_label = tk.Label(self.frame_haut, text=f"{moyennes['argent']:.2f}", bg="#43a7c8", fg="white", font=("Arial", 10,"bold"))
        argent_value_label.pack(side="left")

        # Affichage de l'humeur moyenne
        humeur_label = tk.Label(self.frame_haut, image=self.image_humeur, bg="#43a7c8")
        humeur_label.pack(side="left", padx=5)
        Tooltip(humeur_label, text="Humeur")  # Ajouter une info-bulle pour l'humeur

        humeur_value_label = tk.Label(self.frame_haut, text=f"{moyennes['humeur']:.2f}", bg="#43a7c8", fg="white", font=("Arial", 10,"bold"))
        humeur_value_label.pack(side="left")


        soldat_valeur_label = tk.Label(self.frame_haut, text=soldats, bg="#43a7c8", fg="white", font=("Arial", 10,"bold"))
        soldat_valeur_label.pack(side="right")

        soldat_label = tk.Label(self.frame_haut, image=self.image_soldats, bg="#43a7c8")
        soldat_label.pack(side="right", padx=5)
        Tooltip(soldat_label, text="soldats")  # Ajouter une info-bulle pour les ressources

        
        richesse_valeur_label = tk.Label(self.frame_haut, text=richesse, bg="#43a7c8", fg="white", font=("Arial", 10,"bold"))
        richesse_valeur_label.pack(side="right")

        richesse_label = tk.Label(self.frame_haut, image=self.image_richesse, bg="#43a7c8")
        richesse_label.pack(side="right", padx=5)
        Tooltip(richesse_label, text="Richesse (impôts)")  # Ajouter une info-bulle pour les ressources

        

    def fermer_village(self):
        """Ferme le village et notifie le callback."""
        if self.on_close:
            callback = self.on_close
            self.on_close = None  # Évite la récursion
            callback()
        self.window.destroy()
