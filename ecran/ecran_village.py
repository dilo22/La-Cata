import tkinter as tk
from element.construction import ElementBuilder
import random
from PIL import Image, ImageTk
from tkinter import Label
from tkinter.ttk import Style

class Tooltip:
    """Classe pour afficher une info-bulle au survol d'un widget."""
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tooltip = None
        self.widget.bind("<Enter>", self.show_tooltip)
        self.widget.bind("<Leave>", self.hide_tooltip)

    def show_tooltip(self, event):
        if not self.tooltip:
            x, y, _, _ = self.widget.bbox("insert")
            x += self.widget.winfo_rootx() + 25
            y += self.widget.winfo_rooty() + 25
            self.tooltip = tk.Toplevel(self.widget)
            self.tooltip.wm_overrideredirect(True)
            self.tooltip.wm_geometry(f"+{x}+{y}")
            label = Label(self.tooltip, text=self.text, bg="lightyellow", fg="black", relief="solid", borderwidth=1, font=("Arial", 10))
            label.pack()

    def hide_tooltip(self, event):
        if self.tooltip:
            self.tooltip.destroy()
            self.tooltip = None

class Village:
    def __init__(self, root, village_name="Village Médiéval", emplacements=None, on_close=None, gestionnaire_villages=None):
        self.window = tk.Toplevel(root)
        self.root = root
        self.gestionnaire_villages = gestionnaire_villages 
        self.window.title(f"Gestion de {village_name}")
        self.window.geometry("1450x750")
        self.window.config(bg="wheat")
        self.on_close = on_close  # Callback pour signaler la fermeture
        self.emplacements = emplacements  # Emplacements sauvegardés ou générés
        self.image_ressources = None
        self.image_argent = None
        self.image_humeur = None
        self.image_personnes = None
        self.image_action_icons = {}  # Dictionnaire pour stocker les icônes des actions
        self.window.title(village_name)
        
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

    def action_construire_eglise(self):
        """Permet à l'utilisateur de choisir un emplacement pour l'église."""
        if "church" in self.emplacements and self.emplacements["church"] is None:
            self.afficher_notification("Cliquez sur le canvas pour placer l'église.")

        def on_canvas_click(event):
            if "church" in self.emplacements and self.emplacements["church"] is not None:
                self.afficher_notification("Vous ne pouvez construire qu'une seule église.")
                return
            x, y = event.x, event.y
            self.builder.create_church(x, y)  # Place l'église à l'emplacement cliqué
            self.sauvegarder_batiment("church", x, y)
            self.afficher_notification(f"Église construite à ({x}, {y})")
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
    def ouvrir_infos_personnes(self):
        """Ouvre une fenêtre pop-up pour afficher les informations des personnes avec un design amélioré."""

        # Créer une nouvelle fenêtre
        popup = tk.Toplevel(self.root)
        popup.title("Informations des Personnes")
        popup.geometry("230x500")
        popup.config(bg="white")

        # Ajouter un cadre principal pour contenir le Canvas et la barre de défilement
        frame_principal = tk.Frame(popup, bg="white")
        frame_principal.pack(fill="both", expand=True)

        # Ajouter un Canvas et une barre de défilement verticale
        canvas = tk.Canvas(frame_principal, bg="white", highlightthickness=0)
        scrollbar = tk.Scrollbar(frame_principal, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="white")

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
                card = tk.Frame(scrollable_frame, bg="#f0f8ff", relief="raised", borderwidth=2)
                card.pack(fill="x", padx=10, pady=5)

                # Afficher les informations de la personne dans la carte
                tk.Label(card, text=f"Nom: {personne.nom}", bg="#f0f8ff", font=("Arial", 12, "bold"), anchor="w").pack(fill="x", padx=5, pady=2)
                tk.Label(card, text=f"Statut: {personne.statut}", bg="#f0f8ff", anchor="w").pack(fill="x", padx=5)
                tk.Label(card, text=f"Âge: {personne.age}/{personne.esperance_vie}", bg="#f0f8ff", anchor="w").pack(fill="x", padx=5)
                tk.Label(card, text=f"Ressources: {personne.ressources}", bg="#f0f8ff", anchor="w").pack(fill="x", padx=5)
                tk.Label(card, text=f"Argent: {personne.argent}", bg="#f0f8ff", anchor="w").pack(fill="x", padx=5)
                tk.Label(card, text=f"Humeur: {personne.humeur}", bg="#f0f8ff", anchor="w").pack(fill="x", padx=5)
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
        self.builder.create_detailed_house(500, 100)  # Maison en bas du puits
        self.builder.create_detailed_house(610, 100)  # Maison en haut du puits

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
    
    def afficher_sol_rich(self,soldats, richesse):
        """Affiche les moyennes et le nombre de personnes avec des icônes et des info-bulles."""

        # Supprimer les widgets existants pour actualiser les informations
        for widget in self.frame_haut.winfo_children():
            widget.destroy()
        soldat_label = tk.Label(self.frame_haut, image=self.image_soldats, bg="#43a7c8")
        soldat_label.pack(side="right", padx=5)
        Tooltip(soldat_label, text="soldats")  # Ajouter une info-bulle pour les ressources

        soldat_valeur_label = tk.Label(self.frame_haut, text=soldats, bg="#43a7c8", fg="white")
        soldat_valeur_label.pack(side="right")


        richesse_label = tk.Label(self.frame_haut, image=self.image_richesse, bg="#43a7c8")
        richesse_label.pack(side="right", padx=5)
        Tooltip(richesse_label, text="richesse par les impôts")  # Ajouter une info-bulle pour les ressources

        richesse_valeur_label = tk.Label(self.frame_haut, text=richesse, bg="#43a7c8", fg="white")
        richesse_valeur_label.pack(side="right")

    def afficher_moyennes(self, moyennes, total_personnes, details_personnes, nom_village, soldats, richesse):
        """Affiche les moyennes et le nombre de personnes avec des icônes et des info-bulles."""

        # Supprimer les widgets existants pour actualiser les informations
        for widget in self.frame_haut.winfo_children():
            widget.destroy()

        tk.Label(self.frame_haut, text=f"Village : {nom_village}", bg="#43a7c8", fg="white", font=("Arial", 14, "bold")).pack(side="left", padx=10)        # Affichage des personnes
        personnes_label = tk.Label(self.frame_haut, image=self.image_personnes, bg="#43a7c8")
        personnes_label.pack(side="left", padx=5)
        Tooltip(personnes_label, text=details_personnes)  # Ajouter une info-bulle pour les personnes

        personnes_count_label = tk.Label(self.frame_haut, text=total_personnes, bg="#43a7c8", fg="white")
        personnes_count_label.pack(side="left")

        # Affichage des ressources moyennes
        ressources_label = tk.Label(self.frame_haut, image=self.image_ressources, bg="#43a7c8")
        ressources_label.pack(side="left", padx=5)
        Tooltip(ressources_label, text="Ressources")  # Ajouter une info-bulle pour les ressources

        ressources_value_label = tk.Label(self.frame_haut, text=f"{moyennes['ressources']:.2f}", bg="#43a7c8", fg="white")
        ressources_value_label.pack(side="left")

        # Affichage de l'argent moyen
        argent_label = tk.Label(self.frame_haut, image=self.image_argent, bg="#43a7c8")
        argent_label.pack(side="left", padx=5)
        Tooltip(argent_label, text="Argent")  # Ajouter une info-bulle pour l'argent

        argent_value_label = tk.Label(self.frame_haut, text=f"{moyennes['argent']:.2f}", bg="#43a7c8", fg="white")
        argent_value_label.pack(side="left")

        # Affichage de l'humeur moyenne
        humeur_label = tk.Label(self.frame_haut, image=self.image_humeur, bg="#43a7c8")
        humeur_label.pack(side="left", padx=5)
        Tooltip(humeur_label, text="Humeur")  # Ajouter une info-bulle pour l'humeur

        humeur_value_label = tk.Label(self.frame_haut, text=f"{moyennes['humeur']:.2f}", bg="#43a7c8", fg="white")
        humeur_value_label.pack(side="left")


        soldat_valeur_label = tk.Label(self.frame_haut, text=soldats, bg="#43a7c8", fg="white", font=("Arial", 10,"bold"))
        soldat_valeur_label.pack(side="right")

        soldat_label = tk.Label(self.frame_haut, image=self.image_soldats, bg="#43a7c8")
        soldat_label.pack(side="right", padx=5)
        Tooltip(soldat_label, text="soldats")  # Ajouter une info-bulle pour les ressources

        
        richesse_valeur_label = tk.Label(self.frame_haut, text=richesse, bg="#43a7c8", fg="white", font=("Arial", 10))
        richesse_valeur_label.pack(side="right")

        richesse_label = tk.Label(self.frame_haut, image=self.image_richesse, bg="#43a7c8")
        richesse_label.pack(side="right", padx=5)
        Tooltip(richesse_label, text="richesse par les impôts")  # Ajouter une info-bulle pour les ressources

        

    def fermer_village(self):
        """Ferme le village et notifie le callback."""
        if self.on_close:
            callback = self.on_close
            self.on_close = None  # Évite la récursion
            callback()
        self.window.destroy()
