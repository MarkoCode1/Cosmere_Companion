import tkinter as tk
import series_select  
import search_window

root = tk.Tk()
root.title("Welcome to the Cosmere Companion App")
root.geometry("800x500")

label = tk.Label(root, text = "Welcome to the Cosmere Companion App", font = ("Times New Roman", 20))
label.pack(pady=50)

def on_click():
    root.withdraw()
    series_select.open_window(root)

button = tk.Button(root, text = "Start Here", command = on_click, width = 20, height = 2, font = ("Times New Roman", 14))
button.pack()

root.mainloop()