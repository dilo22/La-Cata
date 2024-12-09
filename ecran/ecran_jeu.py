import tkinter as tk
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
from librairie.graphique.graphique_interface import GraphiqueInterface
from ecran.ecran import Ecran
from element.fief import Fief
from ecran.ecran_village import Village
from element.gestionnaire_villages import GestionnaireVillages
from PIL import Image, ImageTk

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

    def initialiser_interface(self):
        self.fenetre_jeu = self.graphique.creer_fenetre("La Cata", 1400, 750, "images/icone.ico")
        # Chargement de l'image
        image_path = "images/acheter_village.png"
        image_width = 50  
        image_height = 50  
        self.image_action = self.graphique._creer_image(image_path, image_width, image_height, master=self.fenetre_jeu)
        # Créer la structure de la fenêtre
        frame_principale = self.graphique.creer_frame(self.fenetre_jeu, bg="green", width=1370, height=750)
        frame_principale.pack(fill="both", expand=True)

        # Section du haut pour les statistiques
        frame_haut = self.graphique.creer_frame(frame_principale, bg="green", height=50)
        frame_haut.pack(side="top", fill="x", padx=10, pady=10)
        self.stats_label = tk.Label(frame_haut, text="Informations sur le fief", bg="green", fg="white", font=("Arial", 12))
        self.stats_label.pack()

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
        self.creer_bouton_action(frame_bas)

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
    def arreter_notifications(self):
        """Annule tous les callbacks 'after'."""
        self.fenetre_jeu.after_cancel(self.notification_label.after_id)
    def masquer_notification(self):
        """Masque le label de notification et désactive le mode d'achat si actif."""
        if self.notification_label.winfo_exists():
            self.notification_label.lower()
        if self.fief.en_mode_achat:  # Vérifie si le mode d'achat est actif
            self.fief.en_mode_achat = False

    def creer_bouton_action(self, parent_frame):
        """Crée le bouton d'action dans la section inférieure."""
        if self.image_action:
            bouton_action_1 = tk.Button(parent_frame, image=self.image_action, command=self.activer_mode_achat)
            bouton_action_1.image = self.image_action
        else:
            bouton_action_1 = tk.Button(parent_frame, text="Ajouter un village", command=self.activer_mode_achat)
        bouton_action_1.pack(side="right", padx=10, pady=10)  # Ajout d'espace pour un meilleur affichage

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
        if village_index not in self.gestionnaire_villages.villages:
            # Si le village n'a pas encore été créé, utilisez le gestionnaire pour le créer
            def village_ferme():
                """Callback pour signaler que le village est fermé."""
                self.gestionnaire_villages.fermer_village(village_index)
                self.afficher_notification(f"Village {village_index + 1} est maintenant fermé.")

            # Générer ou récupérer un nom unique pour le village
            if village_index not in self.gestionnaire_villages.noms_villages:
                self.gestionnaire_villages.noms_villages[village_index] = self.gestionnaire_villages.NOMS_VILLAGES[
                    village_index % len(self.gestionnaire_villages.NOMS_VILLAGES)
                ]
            nom_village = self.gestionnaire_villages.noms_villages[village_index]

            self.gestionnaire_villages.creer_village(
                village_index, self.fenetre_jeu, on_close=village_ferme
            )
            self.afficher_notification(f"Village {nom_village} ouvert avec succès !")
        else:
            nom_village = self.gestionnaire_villages.noms_villages[village_index]
            self.afficher_notification(f"Village {nom_village} est déjà ouvert.")

    """Ouvre un village depuis le fief."""
    """def ouvrir_village(self, village_index):
        
        # Vérifier si le village est accessible
        if village_index not in self.gestionnaire_villages.villages:
            # Si le village n'a pas encore été créé, utilisez le gestionnaire pour le créer
            def village_ferme():
                "Callback pour signaler que le village est fermé."
                self.gestionnaire_villages.fermer_village(village_index)
                self.afficher_notification(f"Village {village_index + 1} est maintenant fermé.")

            village_name = f"Village {village_index + 1}"
            self.gestionnaire_villages.creer_village(
                village_index, self.fenetre_jeu, village_name, on_close=village_ferme
            )
            self.afficher_notification(f"Village {village_index + 1} ouvert avec succès !")
        else:
            self.afficher_notification(f"Village {village_index + 1} est déjà ouvert.")"""

    def afficher(self):
        """Affiche la fenêtre principale du jeu."""
        if not self.fenetre_jeu:
            self.initialiser_interface()
        self.graphique.ouvrir_fenetre(self.fenetre_jeu)
