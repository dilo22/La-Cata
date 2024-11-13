import tkinter as tk
import math

# Créer la fenêtre principale
root = tk.Tk()
root.title("Moulin avec toit, base et porte détaillée")

# Créer le canvas pour dessiner le moulin
canvas = tk.Canvas(root, width=700, height=700, bg="white")
canvas.pack()

# Centre du moulin
center_x, center_y = 200, 200

# Rayon et couleurs des cercles du centre
outer_radius = 30
middle_radius = 20
inner_radius = 10

# Décalage pour éloigner les rectangles des ailes du centre
offset_from_center = 20  # Ajustez cette valeur pour contrôler le décalage

# Dessiner le toit triangulaire en arrière-plan, qui commence au centre des cercles
triangle_height = 100  # Hauteur du triangle (agrandi)
triangle_base = 160  # Largeur de la base du triangle (agrandie)

# Points pour dessiner le triangle
triangle_top_x = center_x
triangle_top_y = center_y - triangle_height  # Position haute du triangle
triangle_left_x = center_x - triangle_base / 2
triangle_left_y = center_y
triangle_right_x = center_x + triangle_base / 2
triangle_right_y = center_y

canvas.create_polygon(
    triangle_top_x, triangle_top_y,
    triangle_left_x, triangle_left_y,
    triangle_right_x, triangle_right_y,
    fill="#8B4513", outline="black", width=2
)

# Dessiner la base rectangulaire du moulin sous le triangle
rectangle_height = 280  # Hauteur du rectangle
rectangle_width = triangle_base  # Largeur du rectangle, égale à la base du triangle

# Points pour dessiner le rectangle
rectangle_top_left_x = triangle_left_x
rectangle_top_left_y = triangle_left_y
rectangle_bottom_right_x = triangle_right_x
rectangle_bottom_right_y = triangle_left_y + rectangle_height

canvas.create_rectangle(
    rectangle_top_left_x, rectangle_top_left_y,
    rectangle_bottom_right_x, rectangle_bottom_right_y,
    fill="gray", outline="black", width=2
)

# Dessiner la porte en bois avec des détails au centre de la base
door_width = 60  # Largeur de la porte (agrandie)
door_height = 120  # Hauteur de la porte (agrandie)
door_top_left_x = center_x - door_width / 2
door_top_left_y = rectangle_bottom_right_y - door_height
door_bottom_right_x = center_x + door_width / 2
door_bottom_right_y = rectangle_bottom_right_y

# Dessiner le rectangle principal de la porte
canvas.create_rectangle(
    door_top_left_x, door_top_left_y,
    door_bottom_right_x, door_bottom_right_y,
    fill="#A0522D", outline="black", width=2
)

# Ajouter des planches verticales
plank_count = 4
plank_spacing = door_width / (plank_count + 1)
for i in range(1, plank_count + 1):
    plank_x = door_top_left_x + i * plank_spacing
    canvas.create_line(plank_x, door_top_left_y, plank_x, door_bottom_right_y, fill="black", width=1)

# Ajouter des barres horizontales pour structurer la porte
bar_height = 10  # Hauteur des barres horizontales
canvas.create_rectangle(
    door_top_left_x, door_top_left_y + 30,
    door_bottom_right_x, door_top_left_y + 30 + bar_height,
    fill="#8B4513", outline="black"
)
canvas.create_rectangle(
    door_top_left_x, door_bottom_right_y - 30 - bar_height,
    door_bottom_right_x, door_bottom_right_y - 30,
    fill="#8B4513", outline="black"
)

# Ajouter une poignée circulaire
handle_radius = 5
handle_x = door_top_left_x + door_width / 3
handle_y = (door_top_left_y + door_bottom_right_y) / 2
canvas.create_oval(
    handle_x - handle_radius, handle_y - handle_radius,
    handle_x + handle_radius, handle_y + handle_radius,
    fill="black"
)

# Ajouter des charnières
hinge_width = 15
hinge_height = 5
canvas.create_rectangle(
    door_bottom_right_x - hinge_width, door_top_left_y + 20,
    door_bottom_right_x, door_top_left_y + 20 + hinge_height,
    fill="gray", outline="black"
)
canvas.create_rectangle(
    door_bottom_right_x - hinge_width, door_bottom_right_y - 20 - hinge_height,
    door_bottom_right_x, door_bottom_right_y - 20,
    fill="gray", outline="black"
)

# Dessiner les cercles concentriques au centre, au-dessus du toit et de la base
canvas.create_oval(
    center_x - outer_radius, center_y - outer_radius,
    center_x + outer_radius, center_y + outer_radius,
    fill="saddlebrown", outline="black", width=2
)

canvas.create_oval(
    center_x - middle_radius, center_y - middle_radius,
    center_x + middle_radius, center_y + middle_radius,
    fill="dimgray", outline="black", width=2
)

canvas.create_oval(
    center_x - inner_radius, center_y - inner_radius,
    center_x + inner_radius, center_y + inner_radius,
    fill="brown", outline="black", width=2
)

# Fonction pour dessiner une aile avec une ligne centrale et des rectangles en contour décalés
def dessiner_aile_detaillée(angle):
    length = 120  # Longueur de l'aile
    width = 20    # Largeur de l'aile
    segments = 5  # Nombre de segments pour l'effet détaillé

    # Calculer les points de la ligne centrale de l'aile, attachée au centre
    start_x = center_x
    start_y = center_y
    end_x = center_x + (outer_radius + length) * math.cos(angle)
    end_y = center_y + (outer_radius + length) * math.sin(angle)

    # Dessiner la ligne centrale de l'aile
    canvas.create_line(start_x, start_y, end_x, end_y, fill="#724f3c", width=4)

    # Dessiner les rectangles en contour autour de la ligne centrale, décalés du centre
    for i in range(segments):
        segment_start_x = center_x + (outer_radius + offset_from_center + i * (length / segments)) * math.cos(angle)
        segment_start_y = center_y + (outer_radius + offset_from_center + i * (length / segments)) * math.sin(angle)
        segment_end_x = center_x + (outer_radius + offset_from_center + (i + 1) * (length / segments)) * math.cos(angle)
        segment_end_y = center_y + (outer_radius + offset_from_center + (i + 1) * (length / segments)) * math.sin(angle)
        
        # Calculer les décalages pour la largeur de chaque segment
        offset_x = width * math.cos(angle + math.pi / 2)
        offset_y = width * math.sin(angle + math.pi / 2)
        
        # Dessiner chaque segment comme un rectangle en contour
        canvas.create_polygon(
            segment_start_x - offset_x, segment_start_y - offset_y,
            segment_start_x + offset_x, segment_start_y + offset_y,
            segment_end_x + offset_x, segment_end_y + offset_y,
            segment_end_x - offset_x, segment_end_y - offset_y,
            outline="#875638", fill="", width=2
        )

# Dessiner les quatre ailes avec une rotation initiale de 30 degrés
initial_angle = math.pi / 6  # 30 degrés en radians
for i in range(4):
    angle = initial_angle + i * math.pi / 2  # Ajouter 90 degrés pour chaque aile
    dessiner_aile_detaillée(angle)

# Lancer la boucle principale Tkinter
root.mainloop()
