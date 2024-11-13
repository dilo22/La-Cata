import tkinter as tk

# Création de la fenêtre principale
root = tk.Tk()
root.title("Fief avec villages en forme de tente ou château")
root.geometry("800x600")

# Création du Canvas
canvas = tk.Canvas(root, width=800, height=600, bg="skyblue")
canvas.pack()

# Fonction pour créer un carré de terrain
def create_square(x, y, size, color):
    canvas.create_rectangle(x, y, x + size, y + size, fill=color, outline="")

# Fonction pour créer un village en forme de tente
def create_tent_village(x, y):
    # Base de la tente
    canvas.create_rectangle(x + 5, y + 15, x + 35, y + 35, fill="tan", outline="black")
    # Toile de tente
    canvas.create_polygon(x, y + 15, x + 20, y - 10, x + 40, y + 15, fill="peru", outline="black")

# Fonction pour créer un village en forme de château
def create_castle_village(x, y):
    # Mur du château
    canvas.create_rectangle(x, y, x + 40, y + 30, fill="gray", outline="black")
    # Tours du château
    canvas.create_rectangle(x - 5, y - 10, x + 5, y, fill="dimgray", outline="black")
    canvas.create_rectangle(x + 35, y - 10, x + 45, y, fill="dimgray", outline="black")
    # Drapeau
    canvas.create_line(x + 20, y - 10, x + 20, y - 20, fill="black", width=2)
    canvas.create_polygon(x + 20, y - 20, x + 30, y - 15, x + 20, y - 10, fill="red", outline="black")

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
    canvas.create_polygon(x, y + 30, x + 20, y, x + 40, y + 30, fill="saddlebrown", outline="black")

# Création du champ vert (terrain principal)
for row in range(15):
    for col in range(20):
        x = col * 40
        y = row * 40
        create_square(x, y, 40, "lightgreen")

# Ajout des villages (deux tentes et deux châteaux)
village_positions = [(200, 150), (600, 150), (200, 400), (600, 400)]
create_tent_village(village_positions[0][0], village_positions[0][1])
create_tent_village(village_positions[1][0], village_positions[1][1])
create_castle_village(village_positions[2][0], village_positions[2][1])
create_castle_village(village_positions[3][0], village_positions[3][1])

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
