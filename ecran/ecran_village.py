import tkinter as tk
from element.construction import ElementBuilder
import random
from PIL import Image, ImageTk
from tkinter import Label, messagebox
from tkinter.ttk import Style
from element.tooltip import Tooltip
from element.personne import Ecclesiastique
from element.gestionnaire_actions import GestionnaireActions
from element.personne import Paysan, Roturier, Artisan  # Assurez-vous d'importer les classes nécessaires
from element.gestionnaire_commentaires import GestionnaireCommentaire
class Village:
    def __init__(self, root, village_name="Village Médiéval", emplacements=None, on_close=None, gestionnaire_villages=None,  id_village=None, gestionnaire_actions=None, joueurs = None, soldats_possedes= None):
        self.gestionnaire_actions = gestionnaire_actions
        self.window = tk.Toplevel(root)
        self.root = root
        self.soldats_possedes = soldats_possedes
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
        self.joueurs = joueurs 
        self.vassalisations = {}
        self.nom = village_name
        self.a_eglise = False  # Indique si le village a une église
        self.impots_actifs = True  # Par défaut, les impôts sont activés
        self.dons = 10  # Pourcentage initial des dons
        
        # Gérer la fermeture de la fenêtre
        self.window.protocol("WM_DELETE_WINDOW", self.fermer_village)
        self.icones = {}
        # Créer les cadres principaux
        self.frame_principale = tk.Frame(self.window)
        self.frame_principale.pack(fill="both", expand=True)
        image_ressources_path = "images/ressources.png"
        image_argent_path = "images/argent.png"
        image_humeur_path = "images/humeur.png"
        image_personnes_path = "images/personnes.png"
        image_soldats_path = "images/soldats.png"
        image_richesse_path = "images/richesse.png"
        image_ressources_globales_path = "images/ressources_globales.png"
        image_width = 50  
        image_height = 50  
        self.image_ressources = self._creer_image(image_ressources_path, image_width, image_height, master=self.frame_principale)
        self.image_argent = self._creer_image(image_argent_path, image_width, image_height, master=self.frame_principale)
        self.image_humeur = self._creer_image(image_humeur_path, image_width, image_height, master=self.frame_principale)
        self.image_personnes = self._creer_image(image_personnes_path, image_width, image_height, master=self.frame_principale)
        self.image_soldats = self._creer_image(image_soldats_path, image_width, image_height, master=self.frame_principale)
        self.image_richesse = self._creer_image(image_richesse_path, image_width, image_height, master=self.frame_principale)
        self.image_ressources_globales = self._creer_image(image_ressources_globales_path, image_width, image_height, master=self.frame_principale)
        # Charger les icônes pour les actions
        self.image_action_icons = {
            "immigration": self._creer_image("images/immigration.png", image_width, image_height, master=self.frame_principale),
            "eglise": self._creer_image("images/eglise.png", image_width, image_height, master=self.frame_principale),
            "vassal": self._creer_image("images/vassal.png", image_width, image_height, master=self.frame_principale),
            "guerre": self._creer_image("images/guerre.png", image_width, image_height, master=self.frame_principale),
            "impots": self._creer_image("images/impots.png", image_width, image_height, master=self.frame_principale)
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

    def sauvegarder_batiment(self, type_batiment, x, y):
        """Sauvegarde dynamiquement la position d'un bâtiment."""
        if self.emplacements is not None:
            self.emplacements[type_batiment] = (x, y)

    def ajouter_boutons_actions(self):
        """Ajoute des boutons d'actions avec des icônes et des info-bulles."""
        actions = [
            ("Immigration", "immigration", self.action_immigration),
            ("Construire une église", "eglise", self.action_construire_eglise),
            ("vassal", "vassal", self.action_vassaliser),
            ("Déclarer la guerre", "guerre", self.action_guerre),
            ("Gérer les impots", "impots", self.action_impots)
        ]

        for text, icon_key, command in actions:
            icon = self.image_action_icons.get(icon_key)
            if icon:
                bouton = tk.Button(self.frame_actions, image=icon, command=command, bg="#43a7c8", relief="flat")
                bouton.image = icon  # Empêche le garbage collection
                bouton.pack(side="right", padx=10, pady=10)
                Tooltip(bouton, text=text)
 
    def action_immigration(self):
        """Ouvre un menu pour gérer l'immigration."""
        fenetre = tk.Toplevel(self.window)
        fenetre.title("Immigration")
        fenetre.geometry("400x500")
        fenetre.configure(bg="#F0BB78")

        # Titre
        tk.Label(fenetre, text="Choisissez les types et quantités", font=("Arial", 14, "bold"), bg="#F0BB78", fg="black").pack(pady=10)

        # Stocker les entrées pour chaque type
        self.immigration_entrees = {}
        self.immigration_quantites = {"Paysan": 0, "Roturier": 0, "Artisan": 0}
        self.immigration_couts = {"Paysan": 10, "Roturier": 20, "Artisan": 30}  # Coûts en ressources

        def mettre_a_jour_total():
            """Mise à jour du coût total en fonction des sélections."""
            total = sum(self.immigration_couts[type_personne] * quantite
                        for type_personne, quantite in self.immigration_quantites.items())
            total_label.config(text=f"Coût total : {total} ressources")

        # Ajouter les options pour chaque type
        for type_personne in self.immigration_quantites:
            frame = tk.Frame(fenetre, bg="#F0BB78")
            frame.pack(pady=10)

            tk.Label(frame, text=f"{type_personne} :", font=("Arial", 12), bg="#F0BB78", fg="black").grid(row=0, column=0, padx=5)

            # Ajouter des boutons + et -
            def incrementer(t):
                self.immigration_quantites[t] += 1
                self.immigration_entrees[t].set(self.immigration_quantites[t])
                mettre_a_jour_total()

            def decrementer(t):
                if self.immigration_quantites[t] > 0:
                    self.immigration_quantites[t] -= 1
                    self.immigration_entrees[t].set(self.immigration_quantites[t])
                    mettre_a_jour_total()

            bouton_moins = tk.Button(frame, text="-", command=lambda t=type_personne: decrementer(t), bg="#8B4513", fg="white")
            bouton_moins.grid(row=0, column=1, padx=5)

            valeur = tk.StringVar(value="0")
            self.immigration_entrees[type_personne] = valeur
            entree = tk.Entry(frame, textvariable=valeur, width=5, justify="center")
            entree.grid(row=0, column=2, padx=5)

            bouton_plus = tk.Button(frame, text="+", command=lambda t=type_personne: incrementer(t), bg="#8B4513", fg="white")
            bouton_plus.grid(row=0, column=3, padx=5)

            tk.Label(frame, text=f"Coût : {self.immigration_couts[type_personne]} ressources", font=("Arial", 10), bg="#F0BB78", fg="black").grid(row=1, column=0, columnspan=4, pady=5)

        # Total
        total_label = tk.Label(fenetre, text="Coût total : 0 ressources", font=("Arial", 12, "bold"), bg="#F0BB78", fg="black")
        total_label.pack(pady=20)

        # Boutons d'action
        def valider_immigration():
            """Valider l'immigration si les ressources sont suffisantes."""
            total = sum(self.immigration_couts[type_personne] * quantite
                        for type_personne, quantite in self.immigration_quantites.items())

            if total > self.gestionnaire_villages.richesse:
                tk.messagebox.showerror("Erreur", "Ressources insuffisantes !")
                return

            # Déduire les ressources et ajouter les personnages
            self.gestionnaire_villages.richesse -= total
            for type_personne, quantite in self.immigration_quantites.items():
                for _ in range(quantite):
                    if type_personne == "Paysan":
                        personnage = Paysan(self.canvas, nom=f"{type_personne} {len(self.gestionnaire_villages.personnages[self.id_village])}")
                    elif type_personne == "Roturier":
                        personnage = Roturier(self.canvas, nom=f"{type_personne} {len(self.gestionnaire_villages.personnages[self.id_village])}")
                    elif type_personne == "Artisan":
                        personnage = Artisan(self.canvas, nom=f"{type_personne} {len(self.gestionnaire_villages.personnages[self.id_village])}")
                    personnage.dessiner(random.randint(100, 1300), random.randint(100, 500))
                    self.gestionnaire_villages.personnages[self.id_village].append(personnage)
                    
            self.gestionnaire_actions.capturer_action("Immigration", "Village")
            # Fermer la fenêtre
            fenetre.destroy()
            self.afficher_notification("Immigration réussie !")

        bouton_valider = tk.Button(fenetre, text="Valider", command=valider_immigration, bg="green", fg="white", font=("Arial", 12, "bold"))
        bouton_valider.pack(side="left", padx=20, pady=20)

        bouton_annuler = tk.Button(fenetre, text="Annuler", command=fenetre.destroy, bg="red", fg="white", font=("Arial", 12, "bold"))
        bouton_annuler.pack(side="right", padx=20, pady=20)

    def action_construire_eglise(self):
        """Permet à l'utilisateur de choisir un emplacement pour l'église, moyennant un coût."""
        COUT_RICHESSE = 50  # Coût en richesse
        COUT_RESSOURCES = 70  # Coût en ressources

        if "church" in self.emplacements and self.emplacements["church"] is not None:
            self.afficher_notification("Vous ne pouvez construire qu'une seule église.")
            return

        # Vérifier si le joueur a les moyens de payer
        if self.gestionnaire_villages.richesse < COUT_RICHESSE:
            self.afficher_notification(
                f"Vous n'avez pas assez de richesse pour construire une église.\nCoût : {COUT_RICHESSE} richesse."
            )
            return

        if self.gestionnaire_villages.ressources_globales < COUT_RESSOURCES:
            self.afficher_notification(
                f"Vous n'avez pas assez de ressources pour construire une église.\nCoût : {COUT_RESSOURCES} ressources."
            )
            return

        # Confirmation avant de construire
        confirmation = messagebox.askyesno(
            "Confirmation de construction",
            f"Construire une église coûtera :\n"
            f"  - {COUT_RESSOURCES} ressources\n"
            f"  - {COUT_RICHESSE} richesse\n\n"
            "Voulez-vous continuer ?"
        )
        if not confirmation:
            self.afficher_notification("Construction annulée.")
            return

        self.afficher_notification("Cliquez sur le canvas pour placer l'église.")

        def on_canvas_click(event):
            if "church" in self.emplacements and self.emplacements["church"] is not None:
                self.afficher_notification("Vous ne pouvez construire qu'une seule église.")
                return

            # Déduire les coûts
            self.gestionnaire_villages.richesse -= COUT_RICHESSE
            self.gestionnaire_villages.ressources_globales -= COUT_RESSOURCES

            x, y = event.x, event.y
            self.builder.create_church(x, y)  # Place l'église à l'emplacement cliqué
            self.sauvegarder_batiment("church", x, y)
            self.a_eglise = True  # Mettre à jour la variable dès que l'église est construite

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

            self.afficher_informations_village(
                moyennes,
                total_personnes,
                details_personnes,
                self.window.title(),
                self.gestionnaire_villages.soldats,
                self.gestionnaire_villages.richesse,
                self.gestionnaire_villages.ressources_globales
            )
            self.afficher_notification("Un nouvel Ecclésiastique a rejoint le village !")
            self.canvas.unbind("<Button-1>")  # Désactiver le mode construction
            self.gestionnaire_actions.capturer_action("Construire une église", "Village")

        self.canvas.bind("<Button-1>", on_canvas_click)

    def action_vassaliser(self):
        """Action pour vassaliser."""
        fenetre_vassalisation = tk.Toplevel(self.window)
        fenetre_vassalisation.title("Demande de Vassalisation")
        fenetre_vassalisation.geometry("500x600")
        fenetre_vassalisation.config(bg="#43a7c8")

        tk.Label(fenetre_vassalisation, text="Choisissez un bot :", bg="#43a7c8", font=("Arial", 12, "bold")).pack(pady=10)

        # Liste des bots non encore sollicités pour une vassalisation
        liste_bots = tk.Listbox(fenetre_vassalisation, selectmode=tk.SINGLE, font=("Arial", 10), width=50)
        liste_bots.pack(pady=10, fill="x")

        if not hasattr(self, "vassalisations"):
            self.vassalisations = {}  # Utiliser un dictionnaire pour enregistrer l'état

        # Filtrer les bots non encore sollicités
        bots_non_sollicites = [
            bot for bot in self.joueurs if bot.est_bot and bot.nom not in self.vassalisations
        ]

        if not bots_non_sollicites:
            liste_bots.insert(0, "Aucun bot disponible pour la vassalisation")
        else:
            for idx, bot in enumerate(bots_non_sollicites):
                liste_bots.insert(idx, f"{bot.nom} - Ressources: {bot.ressources}, Argent: {bot.argent}")

        # Champs d'entrée pour les offres
        tk.Label(fenetre_vassalisation, text="Proposez vos ressources :", bg="#43a7c8", font=("Arial", 12)).pack(pady=10)
        entree_ressources = tk.Entry(fenetre_vassalisation, font=("Arial", 10))
        entree_ressources.pack(pady=5)

        tk.Label(fenetre_vassalisation, text="Proposez votre argent :", bg="#43a7c8", font=("Arial", 12)).pack(pady=10)
        entree_argent = tk.Entry(fenetre_vassalisation, font=("Arial", 10))
        entree_argent.pack(pady=5)

        def envoyer_offre():
            selection = liste_bots.curselection()
            if selection:
                idx = selection[0]
                bot_selectionne = bots_non_sollicites[idx]

                try:
                    ressources_offertes = int(entree_ressources.get())
                    argent_offert = int(entree_argent.get())

                    # Vérification des montants disponibles
                    if ressources_offertes > self.gestionnaire_villages.ressources_globales:
                        tk.messagebox.showerror("Erreur", "Vous n'avez pas assez de ressources.")
                        return
                    if argent_offert > self.gestionnaire_villages.richesse:
                        tk.messagebox.showerror("Erreur", "Vous n'avez pas assez d'argent.")
                        return

                    # Vérification des conditions pour le bot
                    ressources_moitie = bot_selectionne.ressources // 2
                    argent_moitie = bot_selectionne.argent // 2

                    if ressources_offertes < ressources_moitie or argent_offert < argent_moitie:
                        tk.messagebox.showwarning("Échec", f"{bot_selectionne.nom} a refusé votre offre. "
                                                        f"Conditions minimales : {ressources_moitie} ressources et {argent_moitie} argent.")
                        return  # Ne pas ajouter le bot en cas de refus immédiat
                    elif ressources_offertes > bot_selectionne.ressources and argent_offert > bot_selectionne.argent:
                        tk.messagebox.showinfo("Succès", f"{bot_selectionne.nom} a accepté votre offre et devient votre vassal !")
                        bot_selectionne.ressources += ressources_offertes
                        bot_selectionne.argent += argent_offert
                        self.gestionnaire_villages.ressources_globales -= ressources_offertes
                        self.gestionnaire_villages.richesse -= argent_offert
                        self.vassalisations[bot_selectionne.nom] = "acceptée"
                    else:
                        import random
                        decision = random.choice([True, False])
                        if decision:
                            tk.messagebox.showinfo("Succès", f"{bot_selectionne.nom} a accepté votre offre et devient votre vassal !")
                            bot_selectionne.ressources += ressources_offertes
                            bot_selectionne.argent += argent_offert
                            self.gestionnaire_villages.ressources_globales -= ressources_offertes
                            self.gestionnaire_villages.richesse -= argent_offert
                            self.vassalisations[bot_selectionne.nom] = "acceptée"
                        else:
                            tk.messagebox.showwarning("Échec", f"{bot_selectionne.nom} a refusé votre offre.")
                            return  # Ne pas ajouter le bot en cas de refus aléatoire

                    print(f"Demande de vassalisation enregistrée : {bot_selectionne.nom} - {self.vassalisations[bot_selectionne.nom]}")
                    fenetre_vassalisation.destroy()  # Fermer la fenêtre après l'offre

                except ValueError:
                    tk.messagebox.showerror("Erreur", "Veuillez entrer des nombres valides pour les ressources et l'argent.")
                self.gestionnaire_actions.capturer_action("Vassalisation", "Village")


        bouton_envoyer = tk.Button(
            fenetre_vassalisation, text="Envoyer l'offre", command=envoyer_offre,
            bg="green", fg="white", font=("Arial", 12, "bold")
        )
        bouton_envoyer.pack(pady=20)

    def synchroniser_impots_et_percevoir(self):
        """Synchronise les impôts et appelle la méthode pour les percevoir."""
        if self.id_village is not None:
            self.gestionnaire_villages.percevoir_impots(self.id_village)
        else:
            print("Erreur : ID du village introuvable.")

    def action_impots(self):
        """Gérer les impôts et les dons aux ecclésiastiques."""
        print("Action: Gérer les impôts")

        # Création de la fenêtre
        fenetre = tk.Toplevel()
        fenetre.title(f"Gestion des impôts - {self.nom}")
        fenetre.geometry("500x630")
        fenetre.configure(bg="#F0BB78")

        self.icones = {
            "plus": ImageTk.PhotoImage(Image.open("images/plus.png").resize((20, 20))),
            "moins": ImageTk.PhotoImage(Image.open("images/moins.png").resize((20, 20))),
        }

        # Titre
        titre = tk.Label(fenetre, text="Gestion des Impôts", font=("Arial", 14, "bold"), bg="#F0BB78", fg="black")
        titre.pack(pady=10)

        # Section pour les impôts par type de personne
        tk.Label(fenetre, text="Impôts par type de personne :", font=("Arial", 12), bg="#F0BB78", fg="black").pack(pady=10)

        self.entrees_impots = {}  # Stocker les entrées pour chaque type de personne
        for type_personne, valeurs in self.gestionnaire_villages.impots.items():
            if type_personne == "Ecclésiastique":
                continue  # Exclure les ecclésiastiques des impôts

            frame = tk.Frame(fenetre, bg="#F0BB78")
            frame.pack(pady=10)

            tk.Label(frame, text=f"{type_personne} :", font=("Arial", 10), bg="#F0BB78", fg="black").grid(row=0, column=0, padx=5, pady=5)

            # Ressources
            tk.Label(frame, text="Ressources :", font=("Arial", 10), bg="#F0BB78", fg="black").grid(row=1, column=0, padx=5, pady=5)
            entree_ressources = tk.Entry(frame, width=10)
            entree_ressources.insert(0, str(valeurs["ressources"]))
            entree_ressources.grid(row=1, column=1, padx=5)

            # Argent
            tk.Label(frame, text="Argent :", font=("Arial", 10), bg="#F0BB78", fg="black").grid(row=2, column=0, padx=5, pady=5)
            entree_argent = tk.Entry(frame, width=10)
            entree_argent.insert(0, str(valeurs["argent"]))
            entree_argent.grid(row=2, column=1, padx=5)

            # Sauvegarder les entrées
            self.entrees_impots[type_personne] = {
                "ressources": entree_ressources,
                "argent": entree_argent,
            }

        # Section pour les dons ecclésiastiques
        if self.a_eglise:
            tk.Label(fenetre, text="Dons aux ecclésiastiques (% des impôts) :", font=("Arial", 12), bg="#F0BB78", fg="black").pack(pady=10)
            # Slider pour ajuster les dons
            def mettre_a_jour_dons(valeur):
                """Met à jour le montant des dons pour chaque ecclésiastique."""
                valeur = int(valeur)
                self.gestionnaire_villages.dons_ecclesiastiques = valeur
                for village_id, personnages in self.gestionnaire_villages.personnages.items():
                    for personnage in personnages:
                        if isinstance(personnage, Ecclesiastique):
                            personnage.mettre_a_jour_don(valeur)  # Met à jour le don pour chaque ecclésiastique
                print(f"Nouveau montant de dons pour les ecclésiastiques : {valeur}")

            self.slider_dons = tk.Scale( fenetre, from_= 0, to=100, orient="horizontal", length=300, bg="#F0BB78", 
                                        fg="black", troughcolor="#8B4513", highlightbackground="#F0BB78", command=mettre_a_jour_dons)
            self.slider_dons.set(self.gestionnaire_villages.dons_ecclesiastiques)
            self.slider_dons.pack(pady=10)

            # Bouton pour appliquer les changements
            bouton_appliquer = tk.Button(
                fenetre,
                text="Appliquer",
                command=lambda: self.appliquer_changements(fenetre),
                bg="#8B4513",
                fg="white",
                font=("Arial", 10, "bold"),
            )
            bouton_appliquer.pack(pady=20)
                
    def modifier_valeur(self, type_personne, categorie, increment):
        """Modifie la valeur d'un champ (ressources ou argent) pour un type de personne."""
        entree = self.entrees_impots[type_personne][categorie]
        valeur_actuelle = int(entree.get())
        nouvelle_valeur = max(0, valeur_actuelle + increment)  # Empêche les valeurs négatives
        entree.delete(0, tk.END)
        entree.insert(0, str(nouvelle_valeur))

    def appliquer_changements(self, fenetre):
        """Applique les changements des impôts et des dons."""
        # Mettre à jour les impôts par type de personne
        for type_personne, entrees in self.entrees_impots.items():
            self.gestionnaire_villages.impots[type_personne]["ressources"] = int(entrees["ressources"].get())
            self.gestionnaire_villages.impots[type_personne]["argent"] = int(entrees["argent"].get())

        # Mettre à jour les dons ecclésiastiques
        self.gestionnaire_villages.dons_ecclesiastiques = self.slider_dons.get()

        # Fermer la fenêtre
        fenetre.destroy()

        # Rafraîchir l'état du jeu
        self.gestionnaire_villages.mettre_a_jour_humeur()
        print("Changements appliqués aux impôts et aux dons.")

        self.gestionnaire_actions.capturer_action("Gestion des impôts", "Village")

    def action_guerre(self):
        """Action pour déclarer la guerre."""
        if not self.soldats_possedes or sum(self.soldats_possedes.values()) == 0:
            tk.messagebox.showerror("Erreur", "Vous n'avez pas de soldats disponibles pour déclarer la guerre.")
            return

        # Création de la fenêtre
        fenetre_guerre = tk.Toplevel()
        fenetre_guerre.title("Déclaration de Guerre")
        fenetre_guerre.geometry("700x800")
        fenetre_guerre.configure(bg="#D9534F")

        tk.Label(fenetre_guerre, text="Déclaration de Guerre", font=("Arial", 16, "bold"), bg="#D9534F", fg="white").pack(pady=10)

        # Bloc pour sélectionner un ennemi
        tk.Label(fenetre_guerre, text="Choisir un ennemi à attaquer :", font=("Arial", 14), bg="#D9534F", fg="white").pack(pady=10)

        ennemis_frame = tk.Frame(fenetre_guerre, bg="#D9534F")
        ennemis_frame.pack(pady=10)

        ennemis = [bot for bot in self.joueurs if bot.est_bot and bot.nom not in self.vassalisations]
        self.ennemi_selectionne = tk.StringVar()
        self.ennemi_selectionne.set(None)

        if not ennemis:
            tk.Label(ennemis_frame, text="Aucun ennemi disponible pour l'attaque.", bg="#D9534F", fg="white").pack()
        else:
            for ennemi in ennemis:
                tk.Radiobutton(
                    ennemis_frame,
                    text=f"{ennemi.nom} - Ressources: {ennemi.ressources}, Soldats: {ennemi.argent}",
                    variable=self.ennemi_selectionne,
                    value=ennemi.nom,
                    bg="#D9534F",
                    fg="white",
                    selectcolor="#C9302C"
                ).pack(anchor="w", pady=5)

        # Bloc pour afficher les vassaux
        tk.Label(fenetre_guerre, text="Vos vassaux :", font=("Arial", 14), bg="#D9534F", fg="white").pack(pady=10)

        vassaux_frame = tk.Frame(fenetre_guerre, bg="#D9534F")
        vassaux_frame.pack(pady=10)

        vassaux = [bot for bot in self.joueurs if bot.nom in self.vassalisations and self.vassalisations[bot.nom] == "acceptée"]
        self.vassaux_selectionnes = {}

        if not vassaux:
            tk.Label(vassaux_frame, text="Aucun vassal disponible.", bg="#D9534F", fg="white").pack()
        else:
            for vassal in vassaux:
                var = tk.BooleanVar(value=False)
                tk.Checkbutton(
                    vassaux_frame,
                    text=f"{vassal.nom} - Ressources: {vassal.ressources}, Soldats: {vassal.argent}",
                    variable=var,
                    bg="#D9534F",
                    fg="white",
                    selectcolor="#C9302C"
                ).pack(anchor="w", pady=5)
                self.vassaux_selectionnes[vassal.nom] = var

        # Bloc pour sélectionner les soldats à envoyer
        tk.Label(fenetre_guerre, text="Sélectionner les soldats à envoyer :", font=("Arial", 14), bg="#D9534F", fg="white").pack(pady=10)

        soldats_frame = tk.Frame(fenetre_guerre, bg="#D9534F")
        soldats_frame.pack(pady=10)

        self.entrees_soldats = {}
        for type_soldat, quantite in self.soldats_possedes.items():
            frame = tk.Frame(soldats_frame, bg="#D9534F")
            frame.pack(pady=5, fill="x")

            tk.Label(frame, text=f"{type_soldat} (Dispo: {quantite})", bg="#D9534F", fg="white", font=("Arial", 12)).pack(side="left", padx=10)

            entree = tk.Entry(frame, width=5)
            entree.insert(0, "0")
            entree.pack(side="right", padx=10)
            self.entrees_soldats[type_soldat] = {"entry": entree, "quantite_max": quantite}

        # Bouton pour lancer la guerre
        def lancer_guerre():
            ennemi = self.ennemi_selectionne.get()

            if not ennemi or ennemi == "None":
                tk.messagebox.showerror("Erreur", "Veuillez sélectionner un ennemi à attaquer avant de lancer la guerre.")
                return

            soldats_envoyes = {}
            total_force_joueur = 0
            total_force_ennemi = 0

            poids_soldats = {
                "Écuyer": 1,
                "Piquier": 2,
                "Chevalier": 5,
                "Halberdier": 3,
            }

            for type_soldat, data in self.entrees_soldats.items():
                try:
                    quantite_envoyee = int(data["entry"].get())
                    if quantite_envoyee > data["quantite_max"]:
                        tk.messagebox.showerror("Erreur", f"Vous ne pouvez pas envoyer plus de {data['quantite_max']} {type_soldat}.")
                        return
                    if quantite_envoyee > 0:
                        soldats_envoyes[type_soldat] = quantite_envoyee
                        total_force_joueur += poids_soldats[type_soldat] * quantite_envoyee
                except ValueError:
                    tk.messagebox.showerror("Erreur", f"Veuillez entrer un nombre valide pour {type_soldat}.")
                    return

            if not soldats_envoyes:
                tk.messagebox.showerror("Erreur", "Veuillez sélectionner des soldats à envoyer.")
                return

            # Ajouter les forces des vassaux sélectionnés
            for nom_vassal, var in self.vassaux_selectionnes.items():
                if var.get():
                    vassal_objet = next(bot for bot in self.joueurs if bot.nom == nom_vassal)
                    total_force_joueur += vassal_objet.ressources // 10 + vassal_objet.argent // 20

            ennemi_objet = next(bot for bot in self.joueurs if bot.nom == ennemi)
            soldats_ennemi = {
                "Écuyer": ennemi_objet.ressources // 10,
                "Piquier": ennemi_objet.ressources // 20,
                "Chevalier": ennemi_objet.argent // 30,
                "Halberdier": ennemi_objet.argent // 25,
            }

            for type_soldat, quantite in soldats_ennemi.items():
                total_force_ennemi += poids_soldats[type_soldat] * quantite

            victoire = total_force_joueur > total_force_ennemi

            if victoire:
                ressources_gagnees = 50 + total_force_ennemi // 2
                argent_gagne = 30 + total_force_ennemi // 4
                self.gestionnaire_villages.ressources_globales += ressources_gagnees
                self.gestionnaire_villages.richesse += argent_gagne

                tk.messagebox.showinfo(
                    "Victoire !",
                    f"Vous avez gagné la guerre contre {ennemi} !\n"
                    f"Ressources gagnées : {ressources_gagnees}\n"
                    f"Argent gagné : {argent_gagne}"
                )
            else:
                ressources_perdues = 40 + total_force_joueur // 2
                argent_perdu = 20 + total_force_joueur // 4
                self.gestionnaire_villages.ressources_globales -= ressources_perdues
                self.gestionnaire_villages.richesse -= argent_perdu

                tk.messagebox.showinfo(
                    "Défaite...",
                    f"Vous avez perdu la guerre contre {ennemi}...\n"
                    f"Ressources perdues : {ressources_perdues}\n"
                    f"Argent perdu : {argent_perdu}"
                )

            for type_soldat, quantite_envoyee in soldats_envoyes.items():
                perte = quantite_envoyee // 2
                self.soldats_possedes[type_soldat] -= perte
                if self.soldats_possedes[type_soldat] < 0:
                    self.soldats_possedes[type_soldat] = 0

            fenetre_guerre.destroy()

        bouton_lancer = tk.Button(
            fenetre_guerre,
            text="Lancer la guerre",
            command=lancer_guerre,
            bg="#C9302C",
            fg="white",
            font=("Arial", 12, "bold")
        )
        bouton_lancer.pack(pady=20)

        self.gestionnaire_actions.capturer_action("Déclarer la guerre", "Village")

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

        print(f"soldats_possedes: {self.soldats_possedes}")

        # Créer une nouvelle fenêtre
        popup = tk.Toplevel(self.root)
        popup.title("Informations des Soldats")
        popup.geometry("300x350")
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

        # Définir les soldats et leurs informations
        soldats = [
            {"nom": "Écuyer", "image": "images/Écuyer.png"},
            {"nom": "Piquier", "image": "images/Piquier.png"},
            {"nom": "Chevalier", "image": "images/Chevalier.png"},
            {"nom": "Halberdier", "image": "images/Halberdier.png"},
        ]

        # Variables pour suivre les quantités (stockées dans l'instance pour éviter le garbage collection)
        self.quantite_vars = {
            soldat["nom"]: tk.StringVar(value=str(self.soldats_possedes.get(soldat["nom"], 0)))
            for soldat in soldats
        }

        # Méthode pour ajouter les informations d'un soldat
        def ajouter_soldat(nom, image_path):
            frame_soldat = tk.Frame(scrollable_frame, bg="lightblue", relief="raised", borderwidth=2)
            frame_soldat.pack(fill="x", padx=10, pady=5)

            # Charger l'image avec gestion d'erreur
            try:
                image = Image.open(image_path).resize((50, 50), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(image, master=frame_soldat)
                label_image = tk.Label(frame_soldat, image=photo, bg="lightblue")
                label_image.image = photo  # Préserver la référence pour éviter le garbage collection
                label_image.pack(side="left", padx=10)
            except Exception as e:
                print(f"Erreur lors du chargement de l'image {image_path}: {e}")
                label_image = tk.Label(frame_soldat, text="[Image]", bg="lightblue", font=("Arial", 10))
                label_image.pack(side="left", padx=10)

            # Ajouter le nom et la quantité
            label_nom = tk.Label(frame_soldat, text=nom, bg="lightblue", font=("Arial", 12, "bold"))
            label_nom.pack(side="left", padx=10)

            # Afficher la quantité
            label_quantite = tk.Label(frame_soldat, textvariable=self.quantite_vars[nom], bg="lightblue", font=("Arial", 10))
            label_quantite.pack(side="right", padx=10)

            # Debugging : Vérifiez la valeur associée
            print(f"Label pour {nom} : {self.quantite_vars[nom].get()}")

        # Charger les informations des soldats
        for soldat in soldats:
            nom = soldat["nom"]
            image_path = soldat["image"]
            ajouter_soldat(nom, image_path)
            print(f"Ajout de {nom} avec {self.quantite_vars[nom].get()} soldats")

        # Mettre à jour la région défilable
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        # Mise à jour forcée pour afficher les widgets
        popup.update_idletasks()

    def ouvrir_infos_personnes(self):
        """Ouvre une fenêtre pop-up pour afficher les informations des personnes avec un design amélioré."""

        popup = tk.Toplevel(self.root)
        popup.title("Informations des Personnes")
        popup.geometry("300x500")
        popup.config(bg="#43a7c8")
        popup.resizable(width=False, height=False)

        # Cadre principal pour contenir le canvas et la scrollbar
        frame_principal = tk.Frame(popup, bg="white")
        frame_principal.pack(fill="both", expand=True)

        # Canvas et barre de défilement
        canvas = tk.Canvas(frame_principal, bg="#43a7c8", highlightthickness=0)
        scrollbar = tk.Scrollbar(frame_principal, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#43a7c8")

        # Configurer le canvas
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Placement du canvas et de la scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Lier le défilement à la molette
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
                card = tk.Frame(scrollable_frame, bg="lightblue", relief="ridge", borderwidth=2)
                card.pack(fill="x", padx=10, pady=5)

                # Canvas pour dessiner le personnage
                personnage_canvas = tk.Canvas(card, width=50, height=70, bg="lightblue", highlightthickness=0)
                personnage_canvas.pack(side="right", padx=10)

                # Dessiner le personnage
                self.dessiner_personnage_canvas(personnage_canvas, personne)

                # Informations sur la personne
                info_frame = tk.Frame(card, bg="lightblue")
                info_frame.pack(side="left", fill="x", padx=10)

                # Ajouter les informations dans le cadre
                tk.Label(info_frame, text=f"Nom: {personne.nom}", bg="lightblue", font=("Arial", 12, "bold"), anchor="w").pack(fill="x", pady=2)
                tk.Label(info_frame, text=f"Statut: {personne.statut}", bg="lightblue", anchor="w").pack(fill="x")

                if personne.statut == "Ecclésiastique":
                    # Afficher uniquement le don pour les ecclésiastiques
                    tk.Label(info_frame, text=f"Don: {personne.don}", bg="lightblue", anchor="w").pack(fill="x")
                else:
                    # Afficher les informations classiques pour les autres types
                    tk.Label(info_frame, text=f"Âge: {personne.age}/{personne.esperance_vie}", bg="lightblue", anchor="w").pack(fill="x")
                    tk.Label(info_frame, text=f"Ressources: {personne.ressources}", bg="lightblue", anchor="w").pack(fill="x")
                    tk.Label(info_frame, text=f"Argent: {personne.argent}", bg="lightblue", anchor="w").pack(fill="x")
                    tk.Label(info_frame, text=f"Humeur: {personne.humeur}", bg="lightblue", anchor="w").pack(fill="x")
        else:
            # Message si aucune information n'est disponible
            tk.Label(
                scrollable_frame,
                text="Aucune information disponible.",
                bg="#43a7c8",
                fg="red",
                font=("Arial", 12)
            ).pack(anchor="center", pady=20)

        # Mettre à jour la région défilable
        def update_scrollregion(event):
            canvas.configure(scrollregion=canvas.bbox("all"))

        scrollable_frame.bind("<Configure>", update_scrollregion)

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

    def afficher_informations_village(self, moyennes, total_personnes, details_personnes, nom_village, soldats, richesse, ressources_globales):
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

        ressources_globales_valeur_label = tk.Label(self.frame_haut, text=ressources_globales, bg="#43a7c8", fg="white", font=("Arial", 10,"bold"))
        ressources_globales_valeur_label.pack(side="right")

        ressources_globales_label = tk.Label(self.frame_haut, image=self.image_ressources_globales, bg="#43a7c8")
        ressources_globales_label.pack(side="right", padx=5)
        Tooltip(ressources_globales_label, text="Ressources (impôts)")  # Ajouter une info-bulle pour les ressources

    def fermer_village(self):
        """Ferme le village et notifie le callback."""
        self.window.withdraw()  # Cache la fenêtre au lieu de la détruire
        if self.on_close:
            self.on_close()