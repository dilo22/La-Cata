class Ressources1:
    def __init__(self):
        self.reinitialiser()

    def reinitialiser(self):
        """Réinitialise les ressources pour un recalcul."""
        self.total_ressources = 0
        self.total_argent = 0
        self.total_humeur = 0
        self.nombre_habitants = 0

    def ajouter_habitant(self, ressources, argent, humeur):
        self.total_ressources += ressources
        self.total_argent += argent
        self.total_humeur += humeur
        self.nombre_habitants += 1

    def calculer_moyenne_ressources(self):
        return self.total_ressources / self.nombre_habitants if self.nombre_habitants > 0 else 0

    def calculer_moyenne_argent(self):
        return self.total_argent / self.nombre_habitants if self.nombre_habitants > 0 else 0

    def calculer_moyenne_humeur(self):
        return self.total_humeur / self.nombre_habitants if self.nombre_habitants > 0 else 0

    def obtenir_statistiques(self):
        return {
            "Moyenne Ressources": self.calculer_moyenne_ressources(),
            "Moyenne Argent": self.calculer_moyenne_argent(),
            "Moyenne Humeur": self.calculer_moyenne_humeur(),
            "Nombre Habitants": self.nombre_habitants
        }
