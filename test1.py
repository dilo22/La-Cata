import tkinter as tk

# Création de la fenêtre principale
root = tk.Tk()
root.title("Fief avec villages")
root.geometry("800x600")

# Création du Canvas
canvas = tk.Canvas(root, width=800, height=600, bg="skyblue")
canvas.pack()

# Fonction pour créer un carré de terrain
def create_square(x, y, size, color):
    canvas.create_rectangle(x, y, x + size, y + size, fill=color, outline="")

# Fonction pour créer un village
def create_village(x, y):
    # Représentation simple d'un village (carré rouge)
    canvas.create_rectangle(x, y, x + 30, y + 30, fill="red", outline="black")
    # Ajouter un texte pour identifier le village
    canvas.create_text(x + 15, y + 15, text="Village", fill="white", font=("Arial", 8))

# Fonction pour créer un arbre
def create_tree(x, y):
    # Tronc
    canvas.create_rectangle(x + 5, y + 20, x + 15, y + 40, fill="saddlebrown", outline="")
    # Feuillage
    canvas.create_oval(x, y, x + 20, y + 20, fill="green", outline="")

# Fonction pour créer une rivière
def create_river(x, y, width, height):
    canvas.create_rectangle(x, y, x + width, y + height, fill="deepskyblue", outline="")

# Fonction pour créer une montagne
def create_mountain(x, y):
    # Base de la montagne
    canvas.create_polygon(x, y + 30, x + 20, y, x + 40, y + 30, fill="gray", outline="black")

# Création du champ vert (terrain principal)
for row in range(15):
    for col in range(20):
        x = col * 40
        y = row * 40
        create_square(x, y, 40, "lightgreen")

# Ajout des villages
village_positions = [(200, 150), (600, 150), (200, 400), (600, 400)]
for pos in village_positions:
    create_village(pos[0], pos[1])

# Ajout de rivières autour des villages
create_river(150, 100, 500, 20)  # Rivière horizontale
create_river(150, 450, 500, 20)  # Rivière horizontale inférieure
create_river(100, 100, 20, 400)  # Rivière verticale gauche
create_river(680, 100, 20, 400)  # Rivière verticale droite

# Ajout d'arbres autour du champ
tree_positions = [(50, 50), (700, 50), (50, 500), (700, 500), (300, 300), (500, 300)]
for pos in tree_positions:
    create_tree(pos[0], pos[1])

# Ajout de montagnes
mountain_positions = [(400, 50), (100, 300), (700, 300), (400, 500)]
for pos in mountain_positions:
    create_mountain(pos[0], pos[1])

# Lancement de la boucle principale
root.mainloop()
