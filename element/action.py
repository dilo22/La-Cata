import tkinter as tk
from PIL import Image, ImageTk
from librairie.graphique.graphique_interface import GraphiqueInterface

class Action:
    def __init__(self, parent, graphic: GraphiqueInterface):
        self.parent = parent
        self.load_images()
        self.create_buttons()
        self.graphique = graphic

    def load_images(self):
        self.retour_image = self.graphique.creer_image("images/acheter_village.png", 50, 50)

        # On crée le bouton retour qui va contenir l'image retour
        retour_button = self.graphique.creer_button(frame=self.parent, fonction=lambda: self.action_1(), bg="#eaba61",
                                                  image=self.retour_image, width=50, height=50)
        retour_button.pack(side='left', pady=10, padx=10)
        # Charger les images pour les boutons en vérifiant les chemins
        try:
            self.image_action1 = ImageTk.PhotoImage(Image.open("images/acheter_village.png").resize((50, 50)))
            self.image_action2 = ImageTk.PhotoImage(Image.open("images/acheter_village.png").resize((50, 50)))
            self.image_action3 = ImageTk.PhotoImage(Image.open("images/acheter_village.png").resize((50, 50)))
        except Exception as e:
            print("Erreur de chargement des images :", e)
            self.image_action1 = self.image_action2 = self.image_action3 = None

    def create_buttons(self):
        # Créer les boutons en utilisant les images, uniquement si elles sont chargées
        if self.image_action1 and self.image_action2 and self.image_action3:
            self.button_1 = tk.Button(self.parent, image=self.image_action1, command=self.action_1, borderwidth=0)
            self.button_1.place(x=10, y=10, width=50, height=50)

            self.button_2 = tk.Button(self.parent, image=self.image_action2, command=self.action_2, borderwidth=0)
            self.button_2.place(x=70, y=10, width=50, height=50)

            self.button_3 = tk.Button(self.parent, image=self.image_action3, command=self.action_3, borderwidth=0)
            self.button_3.place(x=130, y=10, width=50, height=50)
        else:
            print("Les images n'ont pas pu être chargées, les boutons ne seront pas affichés.")

    def action_1(self):
        print("Action 1 déclenchée")

    def action_2(self):
        print("Action 2 déclenchée")

    def action_3(self):
        print("Action 3 déclenchée")

# Exemple d'utilisation de cette classe
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x100")
    frame_actions = tk.Frame(root, bg="darkgrey", height=100)
    frame_actions.pack(fill="x")
    frame_actions.pack_propagate(False)
    actions = Action(frame_actions)
    root.mainloop()
