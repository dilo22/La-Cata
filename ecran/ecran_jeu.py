import tkinter as tk
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
from librairie.graphique.graphique_interface import GraphiqueInterface
from ecran.ecran import Ecran
from element.fief import Fief
from ecran.ecran_village import Village
from element.gestionnaire_villages import GestionnaireVillages
from PIL import Image, ImageTk
from element.tooltip import Tooltip
from tkinter import messagebox

class EcranJeu(Ecran):
    def __init__(self, graphique: GraphiqueInterface, view_manager_etat: GestionnaireEtatEcran):
        super().__init__()
        self.graphique = graphique
        self.view_manager_etat = view_manager_etat
        self.fenetre_jeu = None
        self.canvas = None
        self.fief = None
        self.notification_label = None  # Label pour afficher les notifications
        self.gestionnaire_villages = GestionnaireVillages()
        self.image_action = None
        self.image_soldats = None
        self.image_richesse = None

    def initialiser_interface(self):
        self.fenetre_jeu = self.graphique.creer_fenetre("La Cata", 1400, 750, "images/icone.ico")
        # Chargement de l'image
        image_path = "images/acheter_village.png"
        image_soldats_path = "images/soldats.png"
        image_richesse_path = "images/richesse.png"
        image_acheter_soldats_path = "images/acheter_soldats.png"
        image_width = 50  
        image_height = 50  
        self.image_acheter_village = self.graphique._creer_image(image_path, image_width, image_height, master=self.fenetre_jeu)
        self.image_acheter_soldats = self.graphique._creer_image(image_acheter_soldats_path, image_width, image_height, master=self.fenetre_jeu)
        self.image_soldats = self.graphique._creer_image(image_soldats_path, image_width, image_height, master=self.fenetre_jeu)
        self.image_richesse = self.graphique._creer_image(image_richesse_path, image_width, image_height, master=self.fenetre_jeu)

        # Créer la structure de la fenêtre
        frame_principale = self.graphique.creer_frame(self.fenetre_jeu, bg="green", width=1370, height=750)
        frame_principale.pack(fill="both", expand=True)

        # Section du haut pour les statistiques
        frame_haut = self.graphique.creer_frame(frame_principale, bg="green", height=50)
        frame_haut.pack(side="top", fill="x", padx=10, pady=10)

        # Cadre pour les informations globales (coin supérieur droit)
        frame_infos_globales = self.graphique.creer_frame(frame_haut, bg="green")
        frame_infos_globales.pack(side="right", padx=10)

        # Ajouter les icônes et les valeurs pour les informations globales
        richesse_label = tk.Label(frame_infos_globales, image=self.image_richesse, bg="green")
        richesse_label.pack(side="left", padx=5)
        Tooltip(richesse_label, text="Richesse (impôts)")

        self.richesse_valeur_label = tk.Label(frame_infos_globales, text=self.gestionnaire_villages.richesse, bg="green", fg="white", font=("Arial", 10, "bold"))
        self.richesse_valeur_label.pack(side="left")

        soldats_label = tk.Label(frame_infos_globales, image=self.image_soldats, bg="green")
        soldats_label.pack(side="left", padx=5)
        Tooltip(soldats_label, text="Soldats")

        self.soldats_valeur_label = tk.Label(frame_infos_globales, text=self.gestionnaire_villages.soldats, bg="green", fg="white", font=("Arial", 10, "bold"))
        self.soldats_valeur_label.pack(side="left")

        # Canvas pour afficher le fief
        frame_centre = self.graphique.creer_frame(frame_principale, bg="skyblue")
        frame_centre.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(frame_centre, width=1400, height=500, bg="lightgreen")
        self.canvas.pack(fill="both", expand=True)

        # Instance du fief
        self.fief = Fief(self.canvas, on_village_click=self.ouvrir_village)

        # Section des actions (agrandi pour mieux gérer l'image)
        frame_bas = self.graphique.creer_frame(frame_principale, bg="green", height=150)  # Augmenté de 100 à 150
        frame_bas.pack(side="bottom", fill="x")
        self.creer_bouton_acheter_village(frame_bas)
        self.creer_bouton_acheter_soldats(frame_bas)

        # Label de notification
        self.notification_label = tk.Label(self.fenetre_jeu, text="", bg="#FFD700", fg="black", font=("Arial", 10), wraplength=300)
        self.notification_label.place(x=10, y=10)  # Positionnez le label en haut à gauche
        self.notification_label.lower()  # Cachez-le au départ

    def afficher_notification(self, message, duree=3000):
        """Affiche un message temporaire à l'écran."""
        self.notification_label.config(text=message)
        self.notification_label.lift()  # Amène le label au premier plan
        if hasattr(self.notification_label, "after_id"):
            self.fenetre_jeu.after_cancel(self.notification_label.after_id)
        self.notification_label.after_id = self.fenetre_jeu.after(duree, self.masquer_notification)

    def masquer_notification(self):
        """Masque le label de notification et désactive le mode d'achat si actif."""
        if self.notification_label.winfo_exists():
            self.notification_label.lower()
        if self.fief.en_mode_achat:  # Vérifie si le mode d'achat est actif
            self.fief.en_mode_achat = False

    def mettre_a_jour_richesse_et_soldats(self):
        """Met à jour l'affichage de la richesse et des soldats dans l'écran fief."""
        if hasattr(self, "richesse_valeur_label"):
            self.richesse_valeur_label.config(text=self.gestionnaire_villages.richesse)
        if hasattr(self, "soldats_valeur_label"):
            self.soldats_valeur_label.config(text=self.gestionnaire_villages.soldats)

    def creer_bouton_acheter_soldats(self, parent_frame):
        """Crée le bouton d'action dans la section inférieure."""
        if self.image_acheter_village:
            bouton_action_1 = tk.Button(parent_frame, image=self.image_acheter_soldats, command=self.ouvrir_fenetre_achat_soldats)
            bouton_action_1.image = self.image_acheter_village
        else:
            bouton_action_1 = tk.Button(parent_frame, text="Acheter soldats", command=self.ouvrir_fenetre_achat_soldats)
        bouton_action_1.pack(side="right", padx=10, pady=10)  # Ajout d'espace pour un meilleur affichage
        Tooltip(bouton_action_1, "Achetez des soldats.")

    def creer_bouton_acheter_village(self, parent_frame):
        """Crée le bouton d'action dans la section inférieure."""
        if self.image_acheter_village:
            bouton_action_1 = tk.Button(parent_frame, image=self.image_acheter_village, command=self.activer_mode_achat)
            bouton_action_1.image = self.image_acheter_village
        else:
            bouton_action_1 = tk.Button(parent_frame, text="Ajouter un village", command=self.activer_mode_achat)
        bouton_action_1.pack(side="right", padx=10, pady=10)  # Ajout d'espace pour un meilleur affichage
        Tooltip(bouton_action_1, "Achetez un nouveau village.")

    def ouvrir_fenetre_achat_soldats(self):
        """Ouvre une fenêtre pour acheter des soldats."""
        soldats = [
            {"nom": "Écuyer", "image": "images/Écuyer.png", "prix": 50},
            {"nom": "Chevalier Piquier", "image": "images/Piquier.png", "prix": 80},
            {"nom": "Chevalier Lancier", "image": "images/Chevalier.png", "prix": 100},
            {"nom": "Chevalier Halberdier", "image": "images/Halberdier.png", "prix": 120},
        ]
        quantites = {soldat["nom"]: 0 for soldat in soldats}
        quantite_vars = {soldat["nom"]: tk.StringVar(value="0") for soldat in soldats}

        def mettre_a_jour_total():
            total = sum(soldat["prix"] * quantites[soldat["nom"]] for soldat in soldats)
            total_label.config(text=f"Total: {total} or")

        def ajouter_soldat(nom):
            quantites[nom] += 1
            quantite_vars[nom].set(str(quantites[nom]))
            mettre_a_jour_total()

        def enlever_soldat(nom):
            if quantites[nom] > 0:
                quantites[nom] -= 1
            quantite_vars[nom].set(str(quantites[nom]))
            mettre_a_jour_total()

        def confirmer_achat():
            """Confirme et effectue l'achat des soldats."""
            # Calculer le total
            total = sum(soldat["prix"] * quantites[soldat["nom"]] for soldat in soldats)

            # Vérifier si l'utilisateur a assez de richesse
            if total > self.gestionnaire_villages.richesse:
                messagebox.showerror("Erreur", "Fonds insuffisants pour cet achat !")
                return

            # Afficher une confirmation avant l'achat
            confirmation = messagebox.askyesno("Confirmation", "Voulez-vous acheter ces soldats ?")
            if not confirmation:
                return  # Annuler l'achat si l'utilisateur clique sur "Non"

            # Effectuer l'achat si confirmé
            self.gestionnaire_villages.richesse -= total
            self.gestionnaire_villages.soldats += sum(quantites.values())
            messagebox.showinfo("Succès", "Soldats achetés avec succès !")
            self.mettre_a_jour_richesse_et_soldats()
            fenetre_achat.destroy()

        fenetre_achat = tk.Toplevel(self.fenetre_jeu)
        fenetre_achat.title("Acheter Soldats")
        fenetre_achat.geometry("400x600")
        fenetre_achat.config(bg="lightblue")

        for soldat in soldats:
            frame_soldat = tk.Frame(fenetre_achat, bg="lightblue")
            frame_soldat.pack(fill="x", pady=10)

            image = Image.open(soldat["image"])
            image = image.resize((50, 50), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(image)

            label_image = tk.Label(frame_soldat, image=photo, bg="lightblue")
            label_image.image = photo
            label_image.pack(side="left", padx=10)

            label_nom = tk.Label(frame_soldat, text=soldat["nom"], bg="lightblue", font=("Arial", 12))
            label_nom.pack(side="left", padx=10)

            bouton_plus = tk.Button(frame_soldat, text="+", command=lambda nom=soldat["nom"]: ajouter_soldat(nom))
            bouton_plus.pack(side="right", padx=5)

            label_quantite = tk.Label(frame_soldat, textvariable=quantite_vars[soldat["nom"]], bg="lightblue")
            label_quantite.pack(side="right", padx=5)

            bouton_moins = tk.Button(frame_soldat, text="-", command=lambda nom=soldat["nom"]: enlever_soldat(nom))
            bouton_moins.pack(side="right", padx=5)

            label_prix = tk.Label(frame_soldat, text=f"Prix: {soldat['prix']} or", bg="lightblue")
            label_prix.pack(side="right", padx=10)

        total_label = tk.Label(fenetre_achat, text="Total: 0 or", bg="lightblue", font=("Arial", 14))
        total_label.pack(pady=10)

        bouton_confirmer = tk.Button(fenetre_achat, text="Acheter", command=confirmer_achat)
        bouton_confirmer.pack(pady=20)

    def activer_mode_achat(self):
        """Active le mode d'achat et attend un clic sur un village."""
        self.afficher_notification("Cliquez sur un village pour l'acheter.")
        def on_village_click(event):
            # Identifier le village cliqué
            for village_index, village_id in self.fief.village_ids.items():
                if self.canvas.find_withtag("current") == (village_id,):
                    if not self.fief.villages_accessibles[village_index]:
                        self.fief.acheter_village(village_index)  # Débloquer le village
                        self.canvas.unbind("<Button-1>")  # Désactiver le mode d'achat après l'achat
                        self.afficher_notification(f"Village {village_index + 1} acheté avec succès !")
                    else:
                        self.afficher_notification("Ce village est déjà accessible.")
                    return

        self.canvas.bind("<Button-1>", on_village_click)

    def ouvrir_village(self, village_index):
        """Ouvre un village depuis le fief."""
        # Conserver une référence au parent valide
        parent_root = self.fenetre_jeu

        # Fermer le fief avant d'ouvrir un village
        if self.fenetre_jeu and self.fenetre_jeu.winfo_exists():
            self.fenetre_jeu.withdraw()  # Cache la fenêtre au lieu de la détruire

        if village_index not in self.gestionnaire_villages.villages:
            # Si le village n'a pas encore été créé, utilisez le gestionnaire pour le créer
            def village_ferme():
                """Callback pour signaler que le village est fermé."""
                self.gestionnaire_villages.fermer_village(village_index)
                self.afficher_notification(f"Village {village_index + 1} est maintenant fermé.")
                self.fenetre_jeu.deiconify()  # Réaffichez le fief lorsque le village est fermé

            # Générer ou récupérer un nom unique pour le village
            if village_index not in self.gestionnaire_villages.noms_villages:
                self.gestionnaire_villages.noms_villages[village_index] = self.gestionnaire_villages.NOMS_VILLAGES[
                    village_index % len(self.gestionnaire_villages.NOMS_VILLAGES)
                ]
            nom_village = self.gestionnaire_villages.noms_villages[village_index]

            # Créer le village
            self.gestionnaire_villages.creer_village(
                village_index, parent_root, on_close=village_ferme
            )
    def ouvrir_village(self, village_index):
        """Ouvre un village depuis le fief."""
        # Conserver une référence au parent valide
        parent_root = self.fenetre_jeu

        # Fermer le fief avant d'ouvrir un village
        if self.fenetre_jeu and self.fenetre_jeu.winfo_exists():
            self.fenetre_jeu.withdraw()  # Cache la fenêtre au lieu de la détruire

        if village_index not in self.gestionnaire_villages.villages:
            # Si le village n'a pas encore été créé, utilisez le gestionnaire pour le créer
            def village_ferme():
                """Callback pour signaler que le village est fermé."""
                self.gestionnaire_villages.fermer_village(village_index)
                self.afficher_notification(f"Village {village_index + 1} est maintenant fermé.")
                self.fenetre_jeu.deiconify()  # Réaffichez le fief lorsque le village est fermé

            # Générer ou récupérer un nom unique pour le village
            if village_index not in self.gestionnaire_villages.noms_villages:
                self.gestionnaire_villages.noms_villages[village_index] = self.gestionnaire_villages.NOMS_VILLAGES[
                    village_index % len(self.gestionnaire_villages.NOMS_VILLAGES)
                ]
            nom_village = self.gestionnaire_villages.noms_villages[village_index]

            # Créer le village
            self.gestionnaire_villages.creer_village(
                village_index, parent_root, on_close=village_ferme
            )
            self.afficher_notification(f"Village {nom_village} ouvert avec succès !")
        else:
            nom_village = self.gestionnaire_villages.noms_villages[village_index]
            self.afficher_notification(f"Village {nom_village} est déjà ouvert.")
    
        

    def afficher(self):
        """Affiche la fenêtre principale du jeu."""
        if not self.fenetre_jeu:
            self.initialiser_interface()
        self.graphique.ouvrir_fenetre(self.fenetre_jeu)
