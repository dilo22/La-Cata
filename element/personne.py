import random
import tkinter as tk

class Personne:
    def __init__(self, canvas, nom, statut, couleur_vetement):
        self.canvas = canvas
        self.nom = nom
        self.statut = statut
        self.couleur_vetement = couleur_vetement  # Couleur des vêtements pour différencier les personnages
        self.esperance_vie = random.randint(30, 100)
        self.age = random.randint(0, self.esperance_vie)
        self.ressources = random.randint(50, 200)
        self.argent = random.randint(20, 100)
        self.humeur = 5

    def afficher_infos(self):
        print(f"Nom: {self.nom}, Statut: {self.statut}, Âge: {self.age}/{self.esperance_vie}, Ressources: {self.ressources}, Argent: {self.argent}, Humeur: {self.humeur}")
        
    def dessiner_personnage(self, x, y):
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

    def dessiner(self, x, y):
        return self.dessiner_personnage(x, y)



"""# Exemple d'utilisation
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

root.mainloop()"""
