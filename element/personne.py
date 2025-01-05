import random
import tkinter as tk

class Personne:
    def __init__(self, canvas, nom, statut, couleur_vetement):
        self.canvas = canvas
        self.nom = nom
        self.statut = statut
        self.couleur_vetement = couleur_vetement  # Couleur des vêtements pour différencier les personnages
        self.esperance_vie = random.randint(50, 100)
        self.age = random.randint(20, self.esperance_vie)
        self.ressources = random.randint(50, 200)
        self.argent = random.randint(20, 100)
        self.humeur = 50 # 50%
        self.position = (0, 0)
        self.affichage = None

    def afficher_infos(self):
        print(f"Nom: {self.nom}, Statut: {self.statut}, Âge: {self.age}/{self.esperance_vie}, "
              f"Ressources: {self.ressources}, Argent: {self.argent}, Humeur: {self.humeur}")

    def dessiner_personnage(self, x, y):
        self.position = (x, y)
        if not isinstance(self.canvas, tk.Canvas):
            raise ValueError("Canvas doit être une instance valide de tkinter.Canvas.")

        # Tête du personnage
        head = self.canvas.create_oval(x, y, x + 10, y + 10, fill="tan", outline="black")
        # Corps du personnage
        body = self.canvas.create_rectangle(x - 2, y + 10, x + 12, y + 25, fill=self.couleur_vetement, outline="black")
        # Bras du personnage
        left_arm = self.canvas.create_rectangle(x - 5, y + 12, x, y + 20, fill="tan", outline="black")
        right_arm = self.canvas.create_rectangle(x + 10, y + 12, x + 15, y + 20, fill="tan", outline="black")
        # Jambes du personnage
        left_leg = self.canvas.create_rectangle(x + 1, y + 25, x + 4, y + 35, fill="brown", outline="black")
        right_leg = self.canvas.create_rectangle(x + 6, y + 25, x + 9, y + 35, fill="brown", outline="black")
        # Nom au-dessus du personnage
        name_text = self.canvas.create_text(x + 5, y - 10, text=self.nom, fill="black", font=("Arial", 8))

        return {
            "head": head,
            "body": body,
            "left_arm": left_arm,
            "right_arm": right_arm,
            "left_leg": left_leg,
            "right_leg": right_leg,
            "name_text": name_text
        }
    def ajuster_humeur(self, changement):
        """Ajuste l'humeur en garantissant qu'elle reste entre 0 et 100."""
        self.humeur = max(0, min(100, self.humeur + changement))

    def detruire_personnage(self, elements):
        """Détruit les éléments graphiques associés au personnage."""
        for element in elements.values():
            self.canvas.delete(element)

    def sauvegarder_infos(self):
        """Retourne un dictionnaire contenant les informations du personnage."""
        return {
            "nom": self.nom,
            "statut": self.statut,
            "age": self.age,
            "esperance_vie": self.esperance_vie,
            "ressources": self.ressources,
            "argent": self.argent,
            "humeur": self.humeur,
            "position": self.position
        }

    def mettre_a_jour_canvas(self, nouveau_canvas):
        """Met à jour le canvas associé au personnage."""
        self.canvas = nouveau_canvas

    def mettre_a_jour_affichage(self):
        """Met à jour l'affichage des ressources."""
        if self.affichage:
            self.affichage.config(text=f"Ressources : {self.ressources}")

    def mettre_a_jour(self, ressources=None, argent=None, humeur=None):
        """Mise à jour des attributs du personnage."""
        if ressources is not None:
            self.ressources += ressources
        if argent is not None:
            self.argent += argent
        if humeur is not None:
            self.humeur += humeur
        self.mettre_a_jour_affichage()

    def est_vivant(self):
        """Retourne True si le personnage est encore vivant, sinon False."""
        return self.age < self.esperance_vie


class Paysan(Personne):
    def __init__(self, canvas, nom):
        super().__init__(canvas, nom, "Paysan", "brown")
        
    def dessiner(self, x, y):
        return self.dessiner_personnage(x, y)

class Roturier(Personne):
    def __init__(self, canvas, nom):
        super().__init__(canvas, nom, "Roturier", "grey")

    def dessiner(self, x, y):
        return self.dessiner_personnage(x, y)

class Artisan(Personne):
    def __init__(self, canvas, nom):
        super().__init__(canvas, nom, "Artisan", "blue")

    def dessiner(self, x, y):
        return self.dessiner_personnage(x, y)

class Ecclesiastique(Personne):
    def __init__(self, canvas, nom):
        super().__init__(canvas, nom, "Ecclésiastique", "black")
        self.ressources = 0  # Pas de ressources
        self.argent = 0  # Pas d'argent
        self.humeur = 0
        self.don = 0
    def definir_pourcentage_dons(self, pourcentage):
        """Définit le pourcentage des impôts attribués à cet ecclésiastique."""
        self.dons  = pourcentage
    def mettre_a_jour_don(self, valeur):
        """Met à jour la valeur du don."""
        self.don = valeur
    def dessiner(self, x, y):
        return self.dessiner_personnage(x, y)


    
