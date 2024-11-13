import tkinter as tk
import math
import random

# Création de la fenêtre principale
root = tk.Tk()
root.title("Test de Rivière")
root.geometry("1400x750")

# Création du canevas
canvas = tk.Canvas(root, width=1400, height=740, bg="lightgreen")
canvas.pack()


# Création d'un label en bas de la fenêtre pour afficher les coordonnées
coord_label = tk.Label(root, text="Position X: 0, Position Y: 0", font=("Arial", 12))
coord_label.pack(pady=5)

def update_mouse_position(event):
    # Mettre à jour le texte du label avec les coordonnées de la souris
    coord_label.config(text=f"Position X: {event.x}, Position Y: {event.y}")

# Liaison du mouvement de la souris avec la fonction update_mouse_position
canvas.bind("<Motion>", update_mouse_position)


# Méthode 1 : Rivière sinusoïdale
def create_sine_wave_river():
    river_width = 20
    amplitude = 70      # Hauteur des ondulations de la rivière
    frequency = 0.009     # Fréquence des ondulations
    start_x = 0
    start_y = 250

    river_path = []
    for x in range(start_x, 1400, 5):  # Incrémente de 20 pixels à chaque étape
        y = start_y + amplitude * math.sin(frequency * x)
        river_path.extend([x, y])

    canvas.create_line(river_path, fill="deepskyblue", width=river_width, smooth=True)

def create_sine_wave_river1():
    river_width1 = 22
    amplitude1 = 70      # Hauteur des ondulations de la rivière
    frequency1 = 0.02  # Fréquence des ondulations pour une courbe plus serrée
    start_x1 = 850       # Position de départ en x
    start_y1 = 320       # Position de départ en y

    river_path1 = []
    for y in range(start_y1, 750, 10):  # Incrémente y pour un mouvement vers le bas
        x = start_x1 + amplitude1 * math.sin(frequency1 * y)  # Applique l'onde sinusoïdale sur x
        river_path1.extend([x, y])

    # Dessine la rivière avec les points calculés
    canvas.create_line(river_path1, fill="deepskyblue", width=river_width1, smooth=True)

# Activer une méthode à la fois pour tester
create_sine_wave_river() 
create_sine_wave_river1()     


# Lancement de la boucle principale
root.mainloop()
