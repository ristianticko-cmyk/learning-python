import tkinter as tk
gui =tk.Tk()
gui.title("APP GUI")
gui.geometry("400x300")

button_1 = tk.Button(gui, text="Tombol di POSISI X=30, Y=50")
button_1 .place(x=30, y=50)

button_2 = tk.Button(gui, text="Tombol di Posisi x=150, y=120")
button_2 .place(x=150, y=120)

gui.mainloop()

