import tkinter as tk
import Mistborn_book
import series_select

def open_window(previous_window):
    series_window = tk.Toplevel(previous_window)
    series_window.title("Series Selection")
    series_window.geometry("500x400")

    label = tk.Label(series_window, text="Select your current series", font=("Times New Roman", 20))
    label.pack(pady=20)

    # --- Series buttons ---
    tk.Button(series_window, text="Mistborn",
              command=lambda: open_mistborn(series_window)).pack(pady=5)
    tk.Button(series_window, text="Stormlight Archive",
              command=lambda: label.config(text="You selected Stormlight Archive!")).pack(pady=5)

    # --- Handlers ---
    def open_mistborn(parent_window):
        series_window.withdraw()  # hide series selection
        Mistborn_book.open_window(parent_window)  # open Mistborn books

    def on_close():
        previous_window.deiconify()
        series_window.destroy()

    series_window.protocol("WM_DELETE_WINDOW", on_close)
