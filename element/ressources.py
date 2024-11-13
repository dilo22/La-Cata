import tkinter as tk
from PIL import Image, ImageTk

class Ressources:
    def __init__(self, parent_frame):
        self.frame = tk.Frame(parent_frame, bg="green")
        self.frame.pack(side="top", fill="x")
        self.argent = 100  
        self.ressources = 50  

        # Chemins vers les images
        chemin_argent = "images/argent1.png"
        chemin_ressources = "images/ressources1.png"

        # Charger les images
        self.image_argent = self._creer_image(chemin_argent, 40, 40, self.frame)
        self.image_ressources = self._creer_image(chemin_ressources, 50, 50, self.frame)

        # Afficher l'icône et le montant d'argent
        self.label_argent_icon = tk.Label(self.frame, image=self.image_argent, bg="green")
        self.label_argent_icon.pack(side="left", padx=5)
        self.label_argent = tk.Label(self.frame, text=f"{self.argent}", font=("Arial", 12), bg="green")
        self.label_argent.pack(side="left", padx=5)

        # Afficher l'icône et le montant des ressources
        self.label_ressources_icon = tk.Label(self.frame, image=self.image_ressources, bg="green")
        self.label_ressources_icon.pack(side="left", padx=5)
        self.label_ressources = tk.Label(self.frame, text=f"{self.ressources}", font=("Arial", 12), bg="green")
        self.label_ressources.pack(side="left", padx=5)

    def update_argent(self, montant):
        self.argent += montant
        self.label_argent.config(text=f"{self.argent}")
    
    def update_ressources(self, valeur):
        self.ressources += valeur
        self.label_ressources.config(text=f"{self.ressources}")

    def _creer_image(self, image_path: str, width: int = None, height: int = None, master=None):
        """
        Charge une image, la redimensionne et la convertit en objet ImageTk.PhotoImage.

        :param image_path: Chemin vers le fichier image.
        :param width: Largeur souhaitée de l'image.
        :param height: Hauteur souhaitée de l'image.
        :param master: Widget parent (optionnel).
        :return: ImageTk.PhotoImage ou None en cas d'erreur.
        """
        try:
            pil_image = Image.open(image_path)
            pil_image = pil_image.resize((width, height), Image.LANCZOS)
            tk_image = ImageTk.PhotoImage(pil_image, master=master)
            return tk_image
        except Exception as e:
            print(f"Erreur lors du chargement de l'image '{image_path}': {e}")
            return None
