import random


class Noble:
    def __init__(self, nom, est_bot=False):
        self.nom = nom  # Nom du noble
        self.est_bot = est_bot  # Indique si c'est un bot ou un joueur humain
        self.ressources = 0  # Ressources initiales
        self.argent = 0  # Argent initial
        self.actions = ["Construire une église", "Recruter des soldats", "Collecter des ressources"]

    def choisir_action(self):
        """Choisit une action automatiquement si c'est un bot."""
        if self.est_bot:
            return random.choice(self.actions)
        return None  # L'humain choisira via l'interface

    def produire_ressources(self):
        """Augmente les ressources du noble."""
        ressources_ajoutees = random.randint(5, 30)  # Ajout aléatoire de 20 à 50 ressources
        argent_ajoute = random.randint(4, 15)  # Ajout aléatoire de 5 à 15 argent

        self.ressources += ressources_ajoutees
        self.argent += argent_ajoute

        print(f"{self.nom} gagne {ressources_ajoutees} ressources et {argent_ajoute} argent. "
              f"Total : {self.ressources} ressources, {self.argent} argent.")