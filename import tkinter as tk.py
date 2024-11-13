import tkinter as tk
from tkinter import messagebox

class MainMenu:
    def __init__(self, root):
        self.root = root
        self.root.title("Menu Principal")
        self.root.geometry("400x300")
        
        # Titre du jeu
        self.title_label = tk.Label(self.root, text="Bienvenue dans le Jeu", font=("Arial", 18))
        self.title_label.pack(pady=20)
        
        # Bouton pour commencer le jeu
        self.start_button = tk.Button(self.root, text="Commencer le Jeu", font=("Arial", 12), command=self.start_game)
        self.start_button.pack(pady=10)
        
        # Bouton pour les paramètres
        self.settings_button = tk.Button(self.root, text="Paramètres", font=("Arial", 12), command=self.open_settings)
        self.settings_button.pack(pady=10)
        
        # Bouton pour les règles du jeu
        self.rules_button = tk.Button(self.root, text="Règles du Jeu", font=("Arial", 12), command=self.show_rules)
        self.rules_button.pack(pady=10)

    def start_game(self):
        # Pour le moment, affiche un message; à adapter quand tu implémenteras le jeu
        messagebox.showinfo("Démarrage du Jeu", "Le jeu va commencer...")

    def open_settings(self):
        # Ouvre la fenêtre des paramètres
        settings_window = tk.Toplevel(self.root)
        Settings(settings_window)

    def show_rules(self):
        # Ouvre la fenêtre des règles du jeu
        rules_window = tk.Toplevel(self.root)
        GameRules(rules_window)

class GameRules:
    def __init__(self, root):
        self.root = root
        self.root.title("Règles du Jeu")
        self.root.geometry("400x300")
        
        # Affiche les règles du jeu
        self.rules_label = tk.Label(self.root, text="Voici les règles du jeu :", font=("Arial", 14))
        self.rules_label.pack(pady=10)
        
        # Texte des règles (à adapter selon ton jeu)
        rules_text = """
        1. Gérer votre fief et vos villages.
        2. Construisez des bâtiments et gérez les ressources.
        3. Maintenez le moral et évitez les révoltes.
        4. Développez votre territoire et défendez-le.
        """
        self.rules_text = tk.Label(self.root, text=rules_text, font=("Arial", 10), justify="left")
        self.rules_text.pack(pady=10)
        
        # Bouton pour fermer la fenêtre des règles
        self.close_button = tk.Button(self.root, text="Fermer", font=("Arial", 12), command=self.root.destroy)
        self.close_button.pack(pady=10)

class Settings:
    def __init__(self, root):
        self.root = root
        self.root.title("Paramètres")
        self.root.geometry("400x300")
        
        # Affiche les paramètres du jeu
        self.settings_label = tk.Label(self.root, text="Paramètres du Jeu", font=("Arial", 14))
        self.settings_label.pack(pady=10)
        
        # Exemple de paramètres (à adapter)
        self.difficulty_label = tk.Label(self.root, text="Niveau de difficulté :", font=("Arial", 12))
        self.difficulty_label.pack(pady=5)
        
        # Options de difficulté
        self.difficulty_var = tk.StringVar(value="Moyen")
        self.easy_button = tk.Radiobutton(self.root, text="Facile", variable=self.difficulty_var, value="Facile")
        self.easy_button.pack()
        self.medium_button = tk.Radiobutton(self.root, text="Moyen", variable=self.difficulty_var, value="Moyen")
        self.medium_button.pack()
        self.hard_button = tk.Radiobutton(self.root, text="Difficile", variable=self.difficulty_var, value="Difficile")
        self.hard_button.pack()
        
        # Bouton pour enregistrer les paramètres
        self.save_button = tk.Button(self.root, text="Enregistrer", font=("Arial", 12), command=self.save_settings)
        self.save_button.pack(pady=10)

    def save_settings(self):
        # Sauvegarde des paramètres sélectionnés
        difficulty = self.difficulty_var.get()
        messagebox.showinfo("Paramètres", f"Paramètres enregistrés : Difficulté - {difficulty}")
        self.root.destroy()

# Exécution de l'application
if __name__ == "__main__":
    root = tk.Tk()
    app = MainMenu(root)
    root.mainloop()
