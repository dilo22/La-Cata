import tkinter as tk

def test_image_button():
    root = tk.Tk()
    image = tk.PhotoImage(file="images/acheter_village.png")
    button = tk.Button(root, image=image)
    button.image = image  # Prevent garbage collection
    button.pack()
    root.mainloop()

test_image_button()
