import tkinter as tk
from PIL import Image, ImageTk
import math

class Fief:
    def __init__(self, canvas):
        self.canvas = canvas
        self.village_positions = [(867, 250), (150, 250), (361, 523), (983, 552)]
        self.tree_positions = [(150, 180), (180, 180), (968, 130), (825, 163), (525, 256), (961, 471), (146, 555), (595, 631), (900, 450)]
        self.mountain_positions = [(793, 81), (1293, 653), (681, 661), (300, 650)]
        
        # Créer les éléments du fief
        self.create_fief()

    def create_fief(self):
        self.create_field()
        self.create_villages()
        self.create_sine_wave_river()  # Rivière 1
        self.create_sine_wave_river1()  # Rivière 2
        self.create_trees()
        self.create_mountains()

    def create_field(self):
        tile_size = 50
        for row in range(int(750 / tile_size)):
            for col in range(int(1400 / tile_size)):
                x = col * tile_size
                y = row * tile_size
                self.canvas.create_rectangle(x, y, x + tile_size, y + tile_size, fill="lightgreen", outline="")

    def create_villages(self):
        # Création des villages avec des positions basées sur la taille de la fenêtre
        for position in self.village_positions:
            self.create_castle_village(position[0], position[1])

    def create_castle_village(self, x, y):
        # Agrandir la base du château
        base = self.canvas.create_rectangle(x, y, x + 60, y + 45, fill="gray", outline="black")
        tower_left = self.canvas.create_rectangle(x - 8, y - 15, x + 8, y, fill="dimgray", outline="black")
        tower_right = self.canvas.create_rectangle(x + 52, y - 15, x + 68, y, fill="dimgray", outline="black")
        flag_line = self.canvas.create_line(x + 30, y - 15, x + 30, y - 30, fill="black", width=2)
        flag = self.canvas.create_polygon(x + 30, y - 30, x + 45, y - 22, x + 30, y - 15, fill="red", outline="black")

        # Création d'un rectangle transparent pour gérer les clics et l'état
        village_id = self.canvas.create_rectangle(x, y, x + 60, y + 45, outline="", tags="village")

        # Associer les événements pour le survol et le clic
        self.canvas.tag_bind(village_id, "<Enter>", lambda e: self.on_village_hover(e, enter=True))
        self.canvas.tag_bind(village_id, "<Leave>", lambda e: self.on_village_hover(e, enter=False))
        self.canvas.tag_bind(village_id, "<ButtonPress-1>", lambda e: self.on_village_click(village_id, pressed=True))
        self.canvas.tag_bind(village_id, "<ButtonRelease-1>", lambda e: self.on_village_click(village_id, pressed=False))

    def on_village_hover(self, event, enter):
        """Change le curseur de la souris lors du survol d'un village."""
        cursor_style = "hand2" if enter else ""  # "hand2" pour survol, normal sinon
        self.canvas.config(cursor=cursor_style)

    def on_village_click(self, village_id, pressed):
        """Change le contour en fonction de l'état du clic."""
        outline_color = "white" if pressed else "black"
        self.canvas.itemconfig(village_id, outline=outline_color)

    # Rivière 1
    def create_sine_wave_river(self):
        river_width = 20
        amplitude = 70
        frequency = 0.009
        start_x = 0
        start_y = 250

        river_path = []
        for x in range(start_x, 1400, 5):
            y = start_y + amplitude * math.sin(frequency * x)
            river_path.extend([x, y])

        self.canvas.create_line(river_path, fill="deepskyblue", width=river_width, smooth=True)

    # Rivière 2
    def create_sine_wave_river1(self):
        river_width1 = 22
        amplitude1 = 70
        frequency1 = 0.02
        start_x1 = 850
        start_y1 = 320

        river_path1 = []
        for y in range(start_y1, 750, 10):
            x = start_x1 + amplitude1 * math.sin(frequency1 * y)
            river_path1.extend([x, y])

        self.canvas.create_line(river_path1, fill="deepskyblue", width=river_width1, smooth=True)

    def create_trees(self):
        for pos in self.tree_positions:
            self.create_tree(pos[0], pos[1])

    def create_tree(self, x, y):
        foliage_size = 30
        self.canvas.create_rectangle(x + 8, y + 20, x + 18, y + 40, fill="saddlebrown", outline="")
        self.canvas.create_oval(x - foliage_size // 2 + 13, y - foliage_size + 20, 
                                x + foliage_size // 2 + 13, y + 20, fill="green", outline="")

    def create_mountains(self):
        for pos in self.mountain_positions:
            self.create_mountain(pos[0], pos[1])

    def create_mountain(self, x, y):
        size = 30
        self.canvas.create_polygon(x, y + size, x + size, y, x + 2 * size, y + size, fill="saddlebrown", outline="black")

# Code principal pour créer le canevas et ajouter le fief
root = tk.Tk()
root.title("Fief avec villages interactifs")
root.geometry("1400x750")

canvas = tk.Canvas(root, width=1400, height=750, bg="lightgreen")
canvas.pack()

fief = Fief(canvas)

root.mainloop()
