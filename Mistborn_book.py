import tkinter as tk
from Mistborn import final_empire
import Mistborn_book
import series_select

from Mistborn.final_empire import open_window as open_final_empire_window


def open_window(previous_window):
    series_window = tk.Toplevel(previous_window)
    series_window.title("Mistborn Books")
    series_window.geometry("500x400")

    label = tk.Label(series_window, text="Select your current book", font=("Times New Roman", 20))
    label.pack(pady=20)

    # --- Series buttons ---
    tk.Button(series_window, text="Mistborn: The final empire",
              command=lambda: open_final_empire(series_window)).pack(pady=5)
    tk.Button(series_window, text="Mistborn: The Well of Ascension",
              command=lambda: open_well_of_ascension(series_window)).pack(pady=5)

    # --- Handlers ---
    def open_final_empire(parent_window):
        series_window.withdraw()  # hide series selection
        final_empire.open_window(parent_window)  # open Mistborn books

    def open_well_of_ascension(parent_window):
        series_window.withdraw()
        final_empire.open_window(parent_window)

    def on_close():
        previous_window.deiconify()
        series_window.destroy()

    series_window.protocol("WM_DELETE_WINDOW", on_close)
