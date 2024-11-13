import random
import tkinter as tk

class Personne:
    def __init__(self, canvas, nom, statut):
        self.canvas = canvas  # Canvas pour dessiner
        self.nom = nom
        self.statut = statut
        self.esperance_vie = random.randint(30, 100)  # Espérance de vie aléatoire entre 30 et 100
        self.age = random.randint(0, self.esperance_vie)  # Âge initial aléatoire
        self.ressources = random.randint(50, 200)  # Montant initial des ressources
        self.argent = random.randint(20, 100)  # Montant initial d'argent
        self.humeur = 5  # Humeur initiale (indice de bonheur)
        
    def afficher_infos(self):
        """Affiche les informations de la personne."""
        print(f"Nom: {self.nom}, Statut: {self.statut}, Âge: {self.age}/{self.esperance_vie}, Ressources: {self.ressources}, Argent: {self.argent}, Humeur: {self.humeur}")

    def dessiner(self, x, y):
        """Méthode pour dessiner un personnage sur le canvas (à personnaliser dans les sous-classes)."""
        # Dessin par défaut (un cercle basique)
        return self.canvas.create_oval(x, y, x + 10, y + 10, fill="tan", outline="black")

    def ajuster_humeur(self, valeur):
        """Ajuste l'humeur en fonction d'une valeur positive ou négative."""
        self.humeur = max(0, min(10, self.humeur + valeur))  # Limite entre 0 et 10

class Paysan(Personne):
    def __init__(self, canvas, nom):
        super().__init__(canvas, nom, statut="Paysan")
        
    def dessiner(self, x, y):
        """Dessin d'un paysan avec une tenue spécifique."""
        # Dessiner la tête
        self.canvas.create_oval(x, y, x + 10, y + 10, fill="tan", outline="black")
        # Dessiner le corps avec des vêtements de paysan (par exemple, tunique marron)
        self.canvas.create_rectangle(x + 2, y + 10, x + 8, y + 20, fill="brown", outline="black")

class Roturier(Personne):
    def __init__(self, canvas, nom):
        super().__init__(canvas, nom, statut="Roturier")

    def dessiner(self, x, y):
        """Dessin d'un roturier avec une tenue spécifique."""
        # Dessiner la tête
        self.canvas.create_oval(x, y, x + 10, y + 10, fill="tan", outline="black")
        # Dessiner le corps avec des vêtements simples (par exemple, tunique grise)
        self.canvas.create_rectangle(x + 2, y + 10, x + 8, y + 20, fill="grey", outline="black")

class Artisan(Personne):
    def __init__(self, canvas, nom):
        super().__init__(canvas, nom, statut="Artisan")

    def dessiner(self, x, y):
        """Dessin d'un artisan avec une tenue spécifique."""
        # Dessiner la tête
        self.canvas.create_oval(x, y, x + 10, y + 10, fill="tan", outline="black")
        # Dessiner le corps avec des vêtements de travail (par exemple, tunique bleue)
        self.canvas.create_rectangle(x + 2, y + 10, x + 8, y + 20, fill="blue", outline="black")

class Ecclesiastique(Personne):
    def __init__(self, canvas, nom):
        super().__init__(canvas, nom, statut="Ecclésiastique")

    def dessiner(self, x, y):
        """Dessin d'un ecclésiastique avec une tenue spécifique."""
        # Dessiner la tête
        self.canvas.create_oval(x, y, x + 10, y + 10, fill="tan", outline="black")
        # Dessiner le corps avec des vêtements religieux (par exemple, robe noire)
        self.canvas.create_rectangle(x + 2, y + 10, x + 8, y + 20, fill="black", outline="black")

# Exemple d'utilisation
root = tk.Tk()
canvas = tk.Canvas(root, width=500, height=500)
canvas.pack()

# Créer des personnages
paysan = Paysan(canvas, "Jean")
roturier = Roturier(canvas, "Pierre")
artisan = Artisan(canvas, "Jacques")
ecclesiastique = Ecclesiastique(canvas, "Claude")

# Dessiner les personnages à différentes positions
paysan.dessiner(50, 50)
roturier.dessiner(100, 50)
artisan.dessiner(150, 50)
ecclesiastique.dessiner(200, 50)

# Afficher les informations des personnages
paysan.afficher_infos()
roturier.afficher_infos()
artisan.afficher_infos()
ecclesiastique.afficher_infos()

root.mainloop()
