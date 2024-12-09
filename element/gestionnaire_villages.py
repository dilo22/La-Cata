import random
from element.personne import Paysan, Roturier, Artisan, Ecclesiastique

class GestionnaireVillages:
    def __init__(self):
        self.villages = {}  # Stocke les villages ouverts {id: village_instance}
        self.personnages = {}  # Associe des personnages à chaque village {id: [personnages]}
        self.emplacements = {}  # Associe des emplacements à chaque village {id: emplacements}
        self.noms_villages = {}
        self.soldats = 0
        self.richesse = 5000
        self.NOMS_VILLAGES = [  # Liste des noms prédéfinis pour les villages
            "Brumedor", "Rochedor", "Boisclair", "Valombre",
            "Écuval", "Lunargent", "Bourvigne", "Montclair"
        ]
    def obtenir_nom_village(self, village_id):
        """Retourne le nom du village en fonction de son ID."""
        return self.noms_villages.get(village_id, f"Village {village_id + 1}")

    def creer_village(self, village_id, root, on_close=None):
        """Crée un village et lui attribue un nom, des emplacements et des personnages."""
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
        gestionnaire_villages=self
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
        village.afficher_informations_village(moyennes, total_personnes, details_personnes, nom_village, self.soldats, self.richesse)
        
        
        return village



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
            #ecclesiastique = Ecclesiastique(canvas, nom=f"Ecclésiastique {i}")
            personnages.extend([paysan, roturier, artisan])

        # Positionner les personnages aléatoirement sur le canvas
        for personnage in personnages:
            x, y = random.randint(100, 1300), random.randint(100, 500)
            personnage.dessiner(x, y)

        return personnages

    def fermer_village(self, village_id):
        """Ferme le village mais conserve ses données jusqu'à la fermeture du jeu."""
        if village_id in self.villages:
            try:
                self.villages[village_id].fermer_village()
            except Exception as e:
                print(f"Erreur lors de la fermeture du village {village_id}: {e}")
            finally:
                del self.villages[village_id]
                print(f"Village {village_id} fermé.")
    
