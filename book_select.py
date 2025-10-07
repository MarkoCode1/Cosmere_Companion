import tkinter as tk
import Mistborn 

def open_window(previous_window):
    book = tk.Toplevel()
    book.title("Book Selection")
    book.geometry("500x400")

    label = tk.Label(book, text = "Select your current book", font = ("Times New Roman", 20))
    label.pack(pady=20)

    def mist():
        Mistborn.open_window_mistborn(book)

    def on_click():
        label.config(text="You selected Mistborn!")
    
    tk.Button(book, text="Mistborn", command= mist).pack(pady=5)
    tk.Button(book, text="Stormlight Archive", command=lambda: label.config(text="You selected Stormlight Archive!")).pack(pady=5)

    # When this window is closed, show the main window again
    def on_close():
        previous_window.deiconify()  # show main window
        book.destroy()

    book.protocol("WM_DELETE_WINDOW", on_close)