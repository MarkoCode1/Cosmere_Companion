import tkinter as tk
import Mistborn_book

def open_window(root_window):
    series_window = tk.Toplevel(root_window)
    series_window.title("Series Selection")
    series_window.geometry("500x400")

    label = tk.Label(series_window, text="Select your current series", font=("Times New Roman", 20))
    label.pack(pady=20)

    # --- Functions ---
    def open_mistborn():
        series_window.withdraw()  # hide series selection window
        Mistborn_book.open_window(root_window)  # pass root window

    def on_close():
        root_window.deiconify()  # show main window
        series_window.destroy()

    # --- Buttons ---
    tk.Button(series_window, text="Mistborn", command=open_mistborn).pack(pady=5)
    tk.Button(series_window, text="Stormlight Archive",
              command=lambda: label.config(text="You selected Stormlight Archive!")).pack(pady=5)

    series_window.protocol("WM_DELETE_WINDOW", on_close)
