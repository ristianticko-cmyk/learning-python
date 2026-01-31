import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("error handling demo")


def hitung():
 try:
  a = float (entry1.get())

  b = float (entry2.get())
  hasil = a/b
  label_hasil.config(text =f"hasil:{hasil}")
 except ValueError:
  messagebox.showerror("INPUT SALAH", "HARAP MASUKKAN ANGKA YANG VALID")
 except ZeroDivisionError:
  messagebox.showerror("ERROR MATEMATIKA","TIDAK BISA MEMBAGI DENGAN NOL!")
  

#input
entry1 =tk.Entry(window, width =20)
entry1 .pack(pady=5)

entry2 =tk.Entry(window, width =20)
entry2 .pack(pady=5)

#button hitung
button =tk.Button(window, text="hitung", command=hitung)
button.pack(pady=5)
#label hasil
label_hasil =tk.Label(window, text ="masukkan 2 angka lalu klik")
label_hasil.pack(pady=5)

window.mainloop()