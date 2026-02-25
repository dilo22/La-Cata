import tkinter as tk
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
from librairie.graphique.graphique_interface import GraphiqueInterface
from enums.ecran_etat_enum import EcranEtat
from ecran.ecran import Ecran
from element.fief import Fief
from ecran.ecran_village import Village
from element.gestionnaire_villages import GestionnaireVillages
from PIL import Image, ImageTk
from element.tooltip import Tooltip
from tkinter import messagebox
from element.noble import Noble
from element.gestionnaire_actions import GestionnaireActions
import random
import time


#soldats_possedes = {}

class EcranJeu(Ecran):
    def __init__(self, graphique: GraphiqueInterface, gestionnaire_etat: GestionnaireEtatEcran):
        super().__init__()
        self.graphique = graphique
        self.gestionnaire_etat = gestionnaire_etat
        self.fenetre_jeu = None
        self.canvas = None
        self.fief = None
        self.notification_label = None  # Label pour afficher les notifications

        # Initialisation des gestionnaires
        self.gestionnaire_actions = GestionnaireActions(gestionnaire_etat, self)  # Passez les arguments nécessaires
        self.gestionnaire_villages = GestionnaireVillages(self.gestionnaire_actions)  # Passez GestionnaireActions
        self.soldats_possedes = {}
        # Images pour les boutons
        self.image_action = None
        self.image_soldats = None
        self.image_richesse = None

        # Liste des joueurs (humains et bots)
        self.joueurs = []
        self.tour_actuel = 0
        self.action_effectuee = False  # Indique si le joueur a effectué une action
        self.evenement_en_cours = False
        self.cycle_termine = False 

    def initialiser_interface(self):
        self.fenetre_jeu = self.graphique.creer_fenetre("La Cata", 1400, 750)
        # Chargement de l'image
        image_chemin = "images/acheter_village.png"
        image_soldats_chemin = "images/soldats.png"
        image_richesse_chemin = "images/richesse.png"
        image_acheter_soldats_chemin = "images/acheter_soldats.png"
        image_ressources_globales = "images/ressources_globales.png"
        image_width = 50  
        image_height = 50  
        self.image_acheter_village = self.graphique._creer_image(image_chemin, image_width, image_height, master=self.fenetre_jeu)
        self.image_acheter_soldats = self.graphique._creer_image(image_acheter_soldats_chemin, image_width, image_height, master=self.fenetre_jeu)
        self.image_soldats = self.graphique._creer_image(image_soldats_chemin, image_width, image_height, master=self.fenetre_jeu)
        self.image_richesse = self.graphique._creer_image(image_richesse_chemin, image_width, image_height, master=self.fenetre_jeu)
        self.image_ressources_globales = self.graphique._creer_image(image_ressources_globales, image_width, image_height, master=self.fenetre_jeu)
        # Ajouter le menu
        self.ajouter_menu()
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
        ressources_globales_label = tk.Label(frame_infos_globales, image=self.image_ressources_globales, bg="green")
        ressources_globales_label.pack(side="left", padx=5)
        Tooltip(ressources_globales_label, text="Ressources (impôts)")

        self.ressources_globales_valeur_label = tk.Label(frame_infos_globales, text=self.gestionnaire_villages.ressources_globales, bg="green", fg="white", font=("Arial", 10, "bold"))
        self.ressources_globales_valeur_label.pack(side="left")
        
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
        # Ajout des joueurs
        #self.joueurs = [Noble("Seigneur Humain", est_bot=False), Noble("Bot 1", est_bot=True)]
        self.joueurs = [Noble("Seigneur Humain", est_bot=False), Noble("Bot 1", est_bot=True), Noble("Bot 2", est_bot=True)
                        , Noble("Bot 3", est_bot=True), Noble("Bot 4", est_bot=True), Noble("Bot 5", est_bot=True)]
        #bouton_menu = tk.Button(frame_centre, text="Menu", command=self.ouvrir_menu, bg="green", fg="white", font=("Arial", 12, "bold"))
        #bouton_menu.place(relx=0.99, rely=0.94, anchor="ne")

        frame_bas = self.graphique.creer_frame(frame_principale, bg="green", height=150)  
        frame_bas.pack(side="bottom", fill="x")
        self.creer_bouton_acheter_village(frame_bas)
        self.creer_bouton_acheter_soldats(frame_bas)
        self.commencer_tours()
        # Label de notification
        self.notification_label = tk.Label(self.fenetre_jeu, text="", bg="#FFD700", fg="black", font=("Arial", 10), wraplength=300)
        self.notification_label.place(x=10, y=10)  # Positionnez le label en haut à gauche
        self.notification_label.lower() 


    def fin_tour(self):
        """Passe au tour suivant, perçoit les impôts, et affiche un événement si nécessaire."""
        if not self.action_effectuee:
            print("Erreur : Une action doit être effectuée avant de terminer le tour.")
            return

        print(f"Fin du tour de {self.joueurs[self.tour_actuel].nom}")

        # Logique de fin de tour (impôts, ressources, etc.)
        for village_id in self.gestionnaire_villages.villages:
            try:
                self.gestionnaire_villages.percevoir_impots(village_id)
            except Exception as e:
                print(f"Erreur lors de la perception des impôts pour le village {village_id} : {e}")

        try:
            self.gestionnaire_villages.augmenter_ressources()
        except Exception as e:
            print(f"Erreur lors de l'augmentation des ressources : {e}")

        for joueur in self.joueurs:
            if joueur.est_bot:
                try:
                    joueur.produire_ressources()
                except Exception as e:
                    print(f"Erreur pour le bot {joueur.nom} : {e}")

        # Passe au joueur suivant
        self.tour_actuel = (self.tour_actuel + 1) % len(self.joueurs)
        self.action_effectuee = False

        if self.tour_actuel == 0:  # Fin du cycle
            print("Tous les joueurs ont terminé leur tour.")
            self.choisir_evenement_aleatoire()
        else:
            print(f"Prochain tour : {self.joueurs[self.tour_actuel].nom}")
            self.fenetre_jeu.after(100, self.commencer_tours)


    def choisir_evenement_aleatoire(self):
        """Choisit un événement aléatoire et affiche un message."""
        liste_evenements = [
            "Récolte Abondante",
            "Famine",
            "Épidémie",
            "Pillage",
            "Incendie"
        ]

        evenement = random.choice(liste_evenements)
        print(f"Événement aléatoire choisi : {evenement}")


        # Appliquer les effets de l'événement
        if evenement == "Récolte Abondante":
            self.reaction_recolte_abondante()
        elif evenement == "Famine":
            self.reaction_famine()
        elif evenement == "Épidémie":
            self.reaction_epidemie()
        elif evenement == "Pillage":
            self.reaction_pillage()
        elif evenement == "Incendie":
            self.reaction_incendie()
            # Continuer le jeu avec le prochain cycle
        self.commencer_tours()

    def reaction_recolte_abondante(self):
        """Effet d'une récolte abondante : augmente les ressources."""
        """for village_id in self.gestionnaire_villages.villages:
            self.gestionnaire_villages.villages[village_id].ressources_globales += 50"""
        self.afficher_notification("Les récoltes ont été abondantes ! Les ressources augmentent")

    def reaction_famine(self):
        """Effet d'une famine : réduit les ressources."""
        """for village_id in self.gestionnaire_villages.villages:
            self.gestionnaire_villages.villages[village_id].ressources_globales -= 30"""
        self.afficher_notification("Une famine frappe le fief ! Les ressources diminuent")

    def reaction_epidemie(self):
        """Effet d'une épidémie : réduit la population et l'humeur."""
        """for village_id in self.gestionnaire_villages.personnages:
            for personnage in self.gestionnaire_villages.personnages[village_id]:
                personnage.humeur -= 2"""
        self.afficher_notification("Une épidémie ravage les villages ! L'humeur diminue")

    def reaction_pillage(self):
        """Effet d'un pillage : réduit l'argent."""
        """for village_id in self.gestionnaire_villages.villages:
            self.gestionnaire_villages.villages[village_id].richesse -= 40"""
        self.afficher_notification("Des pillages ont eu lieu ! L'argent diminue")

    def reaction_incendie(self):
        """Effet d'un incendie : détruit des bâtiments ou réduit les ressources."""
        """for village_id in self.gestionnaire_villages.villages:
            self.gestionnaire_villages.villages[village_id].ressources_globales -= 20"""
        self.afficher_notification("Un incendie détruit des récoltes ! Les ressources diminuent")

    def commencer_tours(self):
        """Gère les tours de jeu."""
        #self.gestionnaire_commentaire.ajouter_commentaire("Le jeu commence. Bonne chance !")
        if not self.joueurs:
            print("Erreur : Aucun joueur disponible.")
            return

        joueur = self.joueurs[self.tour_actuel]
        #print(f"C'est le tour de {joueur.nom}")
        """if joueur.est_bot:
            action = joueur.choisir_action()
            #self.gestionnaire_commentaire.ajouter_commentaire(f"Le bot {joueur.nom} effectue : {action}")
        else:
            #self.gestionnaire_commentaire.ajouter_commentaire(f"C'est votre tour, {joueur.nom}. Effectuez une action.")"""

        if joueur.est_bot:
            # Gérer automatiquement le tour du bot
            try:
                action = joueur.choisir_action()
                print(f"Bot {joueur.nom} effectue : {action}")
                self.gestionnaire_actions.capturer_action(action, "Bot")
            except Exception as e:
                print(f"Erreur lors de l'action du bot {joueur.nom} : {e}")
        else:
            # Attendre que le joueur humain effectue une action
            if not self.action_effectuee:
                self.afficher_notification(f"Tour du joueur humain : {joueur.nom}")
                print(f"Tour du joueur humain : {joueur.nom}")
                # Attendre explicitement une action




    def ouvrir_fenetre_achat_soldats(self):
        """Ouvre une fenêtre pour acheter des soldats."""
        soldats = [
            {"nom": "Écuyer", "image": "images/Écuyer.png", "prix": 50},
            {"nom": "Piquier", "image": "images/Piquier.png", "prix": 80},
            {"nom": "Chevalier", "image": "images/Chevalier.png", "prix": 100},
            {"nom": "Halberdier", "image": "images/Halberdier.png", "prix": 120},
        ]
        quantites = {soldat["nom"]: 0 for soldat in soldats}
        quantite_vars = {soldat["nom"]: tk.StringVar(value="0") for soldat in soldats}

        def mettre_a_jour_total():
            """Met à jour le total affiché."""
            total = sum(soldat["prix"] * quantites[soldat["nom"]] for soldat in soldats)
            total_label.config(text=f"Total: {total} or")

        def ajouter_soldat(nom):
            """Augmente la quantité d'un type de soldat."""
            quantites[nom] += 1
            quantite_vars[nom].set(str(quantites[nom]))
            mettre_a_jour_total()

        def enlever_soldat(nom):
            """Diminue la quantité d'un type de soldat."""
            if quantites[nom] > 0:
                quantites[nom] -= 1
                quantite_vars[nom].set(str(quantites[nom]))
                mettre_a_jour_total()

        def confirmer_achat():
            """Confirme et effectue l'achat des soldats."""
            #global soldats_possedes

            total = sum(soldat["prix"] * quantites[soldat["nom"]] for soldat in soldats)

            if total > self.gestionnaire_villages.richesse:
                messagebox.showerror("Erreur", "Fonds insuffisants pour cet achat !")
                return

            confirmation = messagebox.askyesno("Confirmation", "Voulez-vous acheter ces soldats ?")
            if not confirmation:
                return

            # Mettre à jour les ressources après achat
            self.gestionnaire_villages.richesse -= total
            for nom, quantite in quantites.items():
                if nom in self.soldats_possedes:
                    self.soldats_possedes[nom] += quantite
                else:
                    self.soldats_possedes[nom] = quantite

            self.gestionnaire_villages.soldats += sum(quantites.values())
            messagebox.showinfo("Succès", "Soldats achetés avec succès !")
            self.mettre_a_jour_richesse_ressources_et_soldats()

            # Capture l'action d'achat des soldats
            self.gestionnaire_actions.capturer_action("Acheter soldats", "Fief")

            fenetre_achat.destroy()

        # Fenêtre d'achat
        fenetre_achat = tk.Toplevel(self.fenetre_jeu)
        fenetre_achat.title("Acheter Soldats")
        fenetre_achat.geometry("400x600")
        fenetre_achat.config(bg="lightgreen")

        for soldat in soldats:
            frame_soldat = tk.Frame(fenetre_achat, bg="lightgreen")
            frame_soldat.pack(fill="x", pady=10)

            try:
                image = Image.open(soldat["image"]).resize((50, 50), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(image, master=frame_soldat)
            except Exception as e:
                photo = None

            label_image = tk.Label(frame_soldat, image=photo, bg="lightgreen")
            label_image.image = photo  # Empêche le garbage collection
            label_image.pack(side="left", padx=10)

            label_nom = tk.Label(frame_soldat, text=soldat["nom"], bg="lightgreen", font=("Arial", 12))
            label_nom.pack(side="left", padx=10)

            bouton_plus = tk.Button(frame_soldat, text="+", command=lambda nom=soldat["nom"]: ajouter_soldat(nom))
            bouton_plus.pack(side="right", padx=5)

            label_quantite = tk.Label(frame_soldat, textvariable=quantite_vars[soldat["nom"]], bg="lightgreen", font=("Arial", 12))
            label_quantite.pack(side="right", padx=5)

            bouton_moins = tk.Button(frame_soldat, text="-", command=lambda nom=soldat["nom"]: enlever_soldat(nom))
            bouton_moins.pack(side="right", padx=5)

            label_prix = tk.Label(frame_soldat, text=f"Prix: {soldat['prix']} or", bg="lightgreen", font=("Arial", 10))
            label_prix.pack(side="right", padx=10)

        total_label = tk.Label(fenetre_achat, text="Total: 0 or", bg="lightgreen", font=("Arial", 14))
        total_label.pack(pady=10)

        bouton_confirmer = tk.Button(fenetre_achat, text="Acheter", command=confirmer_achat)
        bouton_confirmer.pack(pady=20)

    def afficher_ressources_villages(self):
        """
        Affiche les ressources proches de chaque village dans une fenêtre Tkinter.
        """
        ressources_villages = self.fief.obtenir_ressources_villages()

        fenetre_ressources = tk.Toplevel(self.fenetre_jeu)
        fenetre_ressources.title("Ressources des Villages")
        fenetre_ressources.geometry("400x400")
        fenetre_ressources.config(bg="#f8f9fa")

        tk.Label(
            fenetre_ressources,
            text="Ressources des Villages :",
            font=("Arial", 16, "bold"),
            bg="#f8f9fa"
        ).pack(pady=10)

        for village in ressources_villages:
            resources = village["resources"]
            text = (
                f"Village {village['village_id']} :\n"
                f"  - Arbres : {resources['arbres']}\n"
                f"  - Montagnes : {resources['montagnes']}\n"
                f"  - Rivières : {'Proche' if resources['rivières'] > 0 else 'Éloigné'}\n"
            )
            tk.Label(
                fenetre_ressources,
                text=text,
                bg="#f8f9fa",
                font=("Arial", 12)
            ).pack(anchor="w", padx=10, pady=5)

    def afficher_notification(self, message, duree=3000):
        """Affiche un message temporaire dans l'écran village."""
        if not hasattr(self, 'notification_label') or self.notification_label is None:
            self.notification_label = tk.Label(self.fenetre_jeu, text="", bg="#FFD700", fg="black", font=("Arial", 10), wraplength=300)
            self.notification_label.place(x=10, y=10)

        self.notification_label.config(text=message)
        self.notification_label.lift()
        self.fenetre_jeu.after(duree, lambda: self.notification_label.lower())


    def ouvrir_menu(self):
        """Ouvre une fenêtre de menu avec des options d'action."""
        menu_window = tk.Toplevel(self.fenetre_jeu)
        menu_window.title("Menu")
        menu_window.geometry("400x400")
        menu_window.config(bg="green")

        tk.Label(menu_window, text="Options de Menu", bg="green", fg="black", font=("Arial", 14, "bold")).pack(pady=20)

        # Boutons dans le menu
        tk.Button(menu_window, text="Afficher Infos Personnes", bg="lightgreen",command=self.ouvrir_infos_personnes, width=20, height=2).pack(pady=10)
        tk.Button(menu_window, text="Afficher Infos Soldats", bg="lightgreen",command=self.ouvrir_infos_soldats, width=20, height=2).pack(pady=10)
        tk.Button(menu_window, text="Sauvegarder la partie", bg="lightgreen",command=self.sauvgarder, width=20, height=2).pack(pady=10)
        tk.Button(menu_window, text="Retourner au Fief", bg="lightgreen",command=self.fermer_village, width=20, height=2).pack(pady=10)
    def ouvrir_infos_personnes(self):
            pass
    def ouvrir_infos_soldats(self):
            pass
    def sauvgarder(self):
            pass
    def fermer_village(self, village_index):
        pass
    def ajouter_menu(self):
        """Ajoute un menu à la fenêtre de jeu."""
        menu_bar = tk.Menu(self.fenetre_jeu)

        # Menu principal
        menu_principal = tk.Menu(menu_bar, tearoff=0)
        menu_principal.add_command(label="Règles du jeu", command=self.afficher_regles)
        menu_principal.add_command(label="Paramètres", command=self.ouvrir_parametres)
        menu_principal.add_command(label="Sauvegarder", command=self.sauvegarder_partie)
        menu_principal.add_separator()
        menu_principal.add_command(label="Quitter partie", command=self.quitter_partie)
            
        # Ajouter le menu principal à la barre de menus
        menu_bar.add_cascade(label="Menu", menu=menu_principal)

        # Ajouter la barre de menus à la fenêtre
        self.fenetre_jeu.config(menu=menu_bar)    
    def afficher_regles(self):
        """Affiche les règles du jeu."""
        self.gestionnaire_etat_ecran.set_etat(EcranEtat.REGLE_JEU)
        self.gestionnaire_etat_ecran.afficher_etat()

    def ouvrir_parametres(self):
        """Ouvre la fenêtre des paramètres."""
        self.gestionnaire_etat.set_etat(EcranEtat.PARAMETRES)
        self.gestionnaire_etat.afficher_etat()

    def sauvegarder_partie(self):
        """Sauvegarde la partie."""
        messagebox.showinfo("Sauvegarder", "La partie a été sauvegardée avec succès.")

    def quitter_partie(self):
        """Ferme la fenêtre du jeu."""
        confirmation = messagebox.askyesno("Quitter", "Voulez-vous vraiment quitter la partie ?")
        if confirmation:
            self.fenetre_jeu.destroy()
    def masquer_notification(self):
        """Masque le label de notification et désactive le mode d'achat si actif."""
        if self.notification_label.winfo_exists():
            self.notification_label.lower()
        if self.fief.en_mode_achat:  # Vérifie si le mode d'achat est actif
            self.fief.en_mode_achat = False

    def mettre_a_jour_richesse_ressources_et_soldats(self):
        """Met à jour l'affichage de la richesse et des soldats dans l'écran fief."""
        if hasattr(self, "richesse_valeur_label"):
            self.richesse_valeur_label.config(text=self.gestionnaire_villages.richesse)
        if hasattr(self, "soldats_valeur_label"):
            self.soldats_valeur_label.config(text=self.gestionnaire_villages.soldats)
        if hasattr(self, "ressources_globales_valeur_label"):
            self.ressources_globales_valeur_label.config(text=self.gestionnaire_villages.ressources_globales)

    def creer_bouton_acheter_soldats(self, parent_frame):
        """Crée le bouton d'action dans la section inférieure."""
        if self.image_acheter_village:
            bouton_action_1 = tk.Button(parent_frame, image=self.image_acheter_soldats, command=self.ouvrir_fenetre_achat_soldats)
            bouton_action_1.image = self.image_acheter_village
        else:
            bouton_action_1 = tk.Button(parent_frame, text="Acheter soldats", command=self.ouvrir_fenetre_achat_soldats)
        bouton_action_1.pack(side="right", padx=10, pady=10)  # Ajout d'espace pour un meilleur affichage
        Tooltip(bouton_action_1, "Acheter des soldats.")

    def creer_bouton(self, parent_frame):
         
         
         bouton_ressources_villages = tk.Button(self.fenetre_jeu,
            text="Voir Ressources des Villages",
            command=self.afficher_ressources_villages,
            bg="#007bff",
            fg="white",
            font=("Arial", 12, "bold"))
         bouton_ressources_villages.pack(pady=10)
    def creer_bouton_acheter_village(self, parent_frame):
        """Crée le bouton d'action dans la section inférieure."""
        if self.image_acheter_village:
            bouton_action_1 = tk.Button(parent_frame, image=self.image_acheter_village, command=self.activer_mode_achat)
            bouton_action_1.image = self.image_acheter_village
        else:
            bouton_action_1 = tk.Button(parent_frame, text="Ajouter un village", command=self.activer_mode_achat)
        bouton_action_1.pack(side="right", padx=10, pady=10)  # Ajout d'espace pour un meilleur affichage
        Tooltip(bouton_action_1, "Acheter un nouveau village.")

    def activer_mode_achat(self):
        """Active le mode d'achat et attend un clic sur un village."""
        self.afficher_notification("Cliquez sur un village pour l'acheter.")

        def on_village_click(event):
            # Identifier le village cliqué
            for village_index, village_id in self.fief.village_ids.items():
                if self.canvas.find_withtag("current") == (village_id,):
                    if not self.fief.villages_accessibles[village_index]:
                        # Calculer le prix du village
                        prix_ressources = self.fief.calculer_prix_village(village_index) * 0.7
                        prix_riche = self.fief.calculer_prix_village(village_index) * 0.3

                        # Vérifier si le joueur a les moyens d'acheter
                        if self.gestionnaire_villages.ressources_globales < prix_ressources:
                            self.afficher_notification(
                                f"Pas assez de ressources pour acheter ce village.\n"
                                f"Coût : {prix_ressources:.0f} ressources et {prix_riche:.0f} richesse."
                            )
                            return

                        if self.gestionnaire_villages.richesse < prix_riche:
                            self.afficher_notification(
                                f"Pas assez de richesse pour acheter ce village.\n"
                                f"Coût : {prix_ressources:.0f} ressources et {prix_riche:.0f} richesse."
                            )
                            return

                        # Confirmation avant l'achat
                        confirmation = messagebox.askyesno(
                            "Confirmation d'achat",
                            f"Voulez-vous acheter ce village ?\n"
                            f"Coût : {prix_ressources:.0f} ressources et {prix_riche:.0f} richesse."
                        )

                        if confirmation:
                            # Effectuer l'achat du village
                            self.fief.acheter_village(village_index)  # Débloquer le village
                            self.gestionnaire_villages.ressources_globales -= prix_ressources
                            self.gestionnaire_villages.richesse -= prix_riche

                            # Capture de l'action "Acheter village"
                            self.gestionnaire_actions.capturer_action("Acheter village", "Fief")

                            # Afficher une notification de succès
                            self.afficher_notification(
                                f"Village {village_index + 1} acheté avec succès pour {prix_ressources:.0f} ressources et {prix_riche:.0f} richesse !"
                            )
                            self.canvas.unbind("<Button-1>")  # Désactiver le mode d'achat après l'achat
                        else:
                            self.afficher_notification("Achat annulé.")
                    else:
                        self.afficher_notification("Ce village est déjà accessible.")
                    return  # Sortir après avoir traité le clic

        self.canvas.bind("<Button-1>", on_village_click)


    def ouvrir_village(self, village_index):
        """Ouvre un village depuis le fief."""
        parent_root = self.fenetre_jeu

        # Fermer le fief avant d'ouvrir un village
        if self.fenetre_jeu and self.fenetre_jeu.winfo_exists():
            self.fenetre_jeu.withdraw()

        # Si le village existe mais est caché, réaffichez-le
        if village_index in self.gestionnaire_villages.villages:
            village = self.gestionnaire_villages.villages[village_index]
            if village.window and not village.window.winfo_ismapped():
                village.window.deiconify()
            else:
                self.afficher_notification(f"Village {village_index + 1} est déjà ouvert.")
        else:
            # Sinon, créez un nouveau village
            self.gestionnaire_villages.creer_village(
                village_index,
                parent_root,
                on_close=lambda: self.village_ferme(village_index),
                joueurs=self.joueurs,
                soldats_possedes=self.soldats_possedes  # Transmettre soldats_possedes ici
            )
            self.afficher_notification(f"Village {village_index + 1} ouvert avec succès !")


    def village_ferme(self, village_index):
        """Callback pour signaler que le village est fermé."""
        if self.fenetre_jeu is not None and not self.fenetre_jeu.winfo_ismapped():
            self.afficher_notification(f"Village {village_index + 1} est maintenant fermé.")
            self.fenetre_jeu.deiconify()

        

    def afficher(self):
        """Affiche la fenêtre principale du jeu."""
        if not self.fenetre_jeu:
            self.initialiser_interface()
        self.graphique.ouvrir_fenetre(self.fenetre_jeu)
