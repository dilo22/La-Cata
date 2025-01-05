import random
from element.personne import Paysan, Roturier, Artisan, Ecclesiastique
from element.gestionnaire_actions import GestionnaireActions

class GestionnaireVillages:
    def __init__(self, gestionnaire_actions):
        self.gestionnaire_actions = gestionnaire_actions # Initialisation du GestionnaireActions
        self.villages = {}  # Stocke les villages ouverts {id: village_instance}
        self.personnages = {}  # Associe des personnages à chaque village {id: [personnages]}
        self.emplacements = {}  # Associe des emplacements à chaque village {id: emplacements}
        self.noms_villages = {}
        self.soldats = 0
        self.richesse = 100
        self.ressources_globales = 100
        #self.impots = 0  # Niveau des impôts (0 = aucun, 1 = faible, 2 = modéré, 3 = élevé)
        self.dons_ecclesiastiques = 10 # Niveau des dons (0 = aucun, 1 = faible, 2 = élevé)
        self.NOMS_VILLAGES = [  # Liste des noms prédéfinis pour les villages
            "Brumedor", "Rochedor", "Boisclair", "Valombre",
            "Écuval", "Lunargent", "Bourvigne", "Montclair"
        ]
        self.impots = {
            "Paysan": {"ressources": 5, "argent": 2},
            "Roturier": {"ressources": 10, "argent": 5},
            "Artisan": {"ressources": 15, "argent": 10},
            "Ecclésiastique": {"ressources": 0, "argent": 0},
        }
        self.dons_ecclesiastiques = 0  # Pourcentage initial des dons

    """def mettre_a_jour_ressources(self):
        #Augmente les ressources de chaque personne dans tous les villages.
        for village_id, habitants in self.personnages.items():
            if not habitants:
                continue  # Ignore les villages sans habitants
            for habitant in habitants:
                habitant.ressources += 10  # Exemple : Ajouter 10 unités de ressources
                print(f"{habitant.nom} (Village {village_id}) a maintenant {habitant.ressources} ressources.")
                habitant.mettre_a_jour_affichage()  # Mettre à jour l'affichage si nécessaire"""

    def mettre_a_jour_dons(self):
        """
        Recalcule les dons pour chaque Ecclésiastique dans tous les villages
        en fonction du pourcentage des dons ecclésiastiques.
        """
        total_impots = sum(
            (self.impots[type_personne]["ressources"] + self.impots[type_personne]["argent"])
            for type_personne in self.impots
        )

        montant_dons = (self.dons_ecclesiastiques / 100) * total_impots

        for village_id, personnages in self.personnages.items():
            for personnage in personnages:
                if isinstance(personnage, Ecclesiastique):
                    personnage.don = montant_dons / len([p for p in personnages if isinstance(p, Ecclesiastique)])
    def obtenir_nom_village(self, village_id):
        """Retourne le nom du village en fonction de son ID."""
        return self.noms_villages.get(village_id, f"Village {village_id + 1}")

    def creer_village(self, village_id, root, on_close=None, joueurs=None, soldats_possedes=None):
        """
        Crée un village et lui attribue un nom, des emplacements et des personnages.
        
        Args:
            village_id (int): ID unique du village.
            root (Tk): Fenêtre racine du village.
            on_close (function, optional): Fonction appelée lors de la fermeture du village.
            soldats_possedes (dict, optional): Soldats disponibles pour le village.
        """
        from ecran.ecran_village import Village

        # Générer ou récupérer le nom du village
        if village_id not in self.noms_villages:
            self.noms_villages[village_id] = self.NOMS_VILLAGES[village_id % len(self.NOMS_VILLAGES)]

        nom_village = self.noms_villages[village_id]

        # Générer ou récupérer les emplacements
        if village_id not in self.emplacements:
            self.emplacements[village_id] = {}

        emplacements = self.emplacements[village_id]

        # Créer l'instance du village
        village = Village(
            root=root,
            village_name=nom_village,
            emplacements=emplacements,
            on_close=on_close,
            gestionnaire_villages=self,
            id_village=village_id,
            gestionnaire_actions=self.gestionnaire_actions,
            joueurs=joueurs,
            soldats_possedes=soldats_possedes  # Passez les soldats ici
        )

        # Ajouter des personnages au village
        if village_id not in self.personnages:
            self.personnages[village_id] = self.creer_personnages(village.canvas)
        else:
            self.restaurer_personnages(village.canvas, self.personnages[village_id])

        self.villages[village_id] = village

        # Calculer les moyennes et les afficher dans le village
        moyennes = self.calculer_moyennes_village(village_id)
        total_personnes = len(self.personnages[village_id]) if village_id in self.personnages else 0
        details_personnes = self.obtenir_details_personnages(village_id)

        # Affiche les moyennes et les informations des personnages
        village.afficher_informations_village(
            moyennes, total_personnes, details_personnes, nom_village, self.soldats, self.richesse, self.ressources_globales
        )

        return village
   
    def mettre_a_jour_humeur(self):
        """
        Met à jour l'humeur de chaque personnage dans chaque village en fonction des impôts, des dons,
        et d'une base fixe d'augmentation naturelle.
        """
        base_fixe = 2  # Augmentation naturelle par tour

        for village_id, personnages in self.personnages.items():
            for personnage in personnages:
                # Calcul des impacts
                impact_impots = sum(
                    (self.impots[type_personne]["ressources"] + self.impots[type_personne]["argent"])
                    for type_personne in ["Paysan", "Roturier", "Artisan"]
                )

                # Réduction selon les dons
                impact_dons = (self.dons_ecclesiastiques / 100) * impact_impots

                # Calcul final du changement d'humeur
                changement_humeur = base_fixe - (impact_impots - impact_dons) / len(personnages)

                # Appliquer le changement à l'humeur du personnage
                personnage.ajuster_humeur(changement_humeur)

            # Mise à jour des informations pour ce village
            moyennes = self.calculer_moyennes_village(village_id)
            total_personnes = len(personnages)
            details_personnes = self.obtenir_details_personnages(village_id)
            nom_village = self.noms_villages.get(village_id, f"Village {village_id + 1}")

            village = self.villages.get(village_id)
            if village:
                village.afficher_informations_village(
                    moyennes, total_personnes, details_personnes, nom_village, self.soldats, self.richesse, self.ressources_globales
                )

    def rafraichir_donnees_globales(self):
        """Met à jour les informations globales dans le fief et les villages."""
        for village_id, village in self.villages.items():
            village.afficher_informations_village(
                moyennes=self.calculer_moyennes_village(village_id),
                total_personnes=len(self.personnages.get(village_id, [])),
                details_personnes=self.obtenir_details_personnages(village_id),
                nom_village=self.noms_villages[village_id],
                soldats=self.soldats,
                richesse=self.richesse,
                ressources_globales=self.ressources_globales
            )

    def obtenir_details_personnages(self, village_id):
        """Retourne un résumé des personnages d'un village donné."""
        if village_id not in self.personnages:
            return "Aucun personnage"

        # Compter les personnages par type
        details = {"Paysan": 0, "Roturier": 0, "Artisan": 0, "Ecclésiastique": 0}
        for personnage in self.personnages[village_id]:
            details[personnage.statut] += 1

        # Créer une chaîne lisible
        return ", ".join([f"{count} {statut}s" for statut, count in details.items() if count > 0])

    def restaurer_personnages(self, canvas, personnages):
        """Restaure les personnages existants sur un nouveau canvas."""
        for personnage in personnages:
            personnage.mettre_a_jour_canvas(canvas)  # Met à jour le canvas
            x, y = personnage.position  # Position sauvegardée
            personnage.dessiner(x, y)  # Redessine le personnage

    def calculer_moyennes_village(self, village_id):
        """Calcule les moyennes des ressources, de l'argent et de l'humeur pour un village."""
        if village_id not in self.personnages:
            return None

        personnages = self.personnages[village_id]
        total_ressources = sum(p.ressources for p in personnages)
        total_argent = sum(p.argent for p in personnages)
        total_humeur = sum(p.humeur for p in personnages)
        total_personnages = len(personnages)

        if total_personnages == 0:
            return {"ressources": 0, "argent": 0, "humeur": 0}

        return {
            "total personnes": total_personnages,
            "ressources": total_ressources / total_personnages,
            "argent": total_argent / total_personnages,
            "humeur": total_humeur / total_personnages
        }

    def creer_personnages(self, canvas):
        """Crée une liste de personnages avec des positions aléatoires."""
        personnages = []
        for i in range(5):
            paysan = Paysan(canvas, nom=f"Paysan {i}")
            roturier = Roturier(canvas, nom=f"Roturier {i}")
            artisan = Artisan(canvas, nom=f"Artisan {i}")
            personnages.extend([paysan, roturier, artisan])

        # Positionner les personnages aléatoirement sur le canvas
        for personnage in personnages:
            x, y = random.randint(100, 1300), random.randint(100, 500)
            personnage.dessiner(x, y)

        return personnages

    def fermer_village(self, village_id):
        """Ferme le village sans supprimer ses données."""
        if village_id in self.villages:
            try:
                self.villages[village_id].fermer_village()
            except Exception as e:
                print(f"Erreur lors de la fermeture du village {village_id}: {e}")
            print(f"Village {village_id} fermé.")
    

    def percevoir_impots(self, village_id):
        """Perçoit les impôts pour un village donné."""
        # Vérifier si le village et les impôts existent
        if village_id not in self.villages:
            print(f"Erreur : Village {village_id} introuvable dans self.villages.")
            return
        if village_id not in self.personnages:
            print(f"Erreur : Personnages introuvables pour le village {village_id}.")
            return
        if not self.impots:
            print("Erreur : Structure d'impôts vide ou non initialisée.")
            return

        # Calcul des impôts
        total_ressources = 0
        total_argent = 0

        for personnage in self.personnages[village_id]:
            type_personne = personnage.statut
            if type_personne in self.impots:
                personnage.ressources -= self.impots[type_personne]["ressources"]
                personnage.argent -= self.impots[type_personne]["argent"]

                total_ressources += self.impots[type_personne]["ressources"]
                total_argent += self.impots[type_personne]["argent"]

        # Mise à jour des richesses globales
        self.richesse += total_argent
        self.ressources_globales += total_ressources

        print(f"Impôts perçus pour le village {village_id} :")
        print(f"Ressources : {total_ressources}, Argent : {total_argent}")
    


    def augmenter_ressources(self):
        """
        Augmente les ressources et l'argent des habitants dans tous les villages.
        """
        for village_id, habitants in self.personnages.items():
            for habitant in habitants:
                if habitant.statut == "Paysan":
                    habitant.ressources += random.randint(20, 30)
                    habitant.argent += random.randint(5, 10)
                elif habitant.statut == "Roturier":
                    habitant.ressources += random.randint(10, 15)
                    habitant.argent += random.randint(15, 25)
                elif habitant.statut == "Artisan":
                    habitant.ressources += random.randint(15, 20)
                    habitant.argent += random.randint(10, 20)
