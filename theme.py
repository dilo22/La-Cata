import tkinter as tk
from tkinter import ttk

class Theme(tk.Tk):
    def __init__(self):
        super().__init__()

        self.style = ttk.Style()
        available_themes = self.style.theme_names()

        self.combo = ttk.Combobox(self, values=available_themes)
        self.combo.pack()

        button = ttk.Button(self, text="Changer le thème", command=self.change_theme)
        button.pack()

    def change_theme(self):
        selected_theme = self.combo.get()
        self.style.theme_use(selected_theme)


if __name__ == "__main__":
    app = Theme()
    app.mainloop()
