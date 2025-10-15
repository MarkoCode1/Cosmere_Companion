import tkinter as tk
import Mistborn

def search():
    query = search_entry.get().lower()
    result_list.delete("1.0", tk.END)
    for person in Mistborn.characters:
        # Assuming each person has .name, .age, .planet, .invested, .description
        if query in person.name.lower():
            result_list.insert(
                tk.END,
                f"Name: {person.name}\n"
                f"Age: {person.age}\n"
                f"Planet: {person.planet}\n"
                f"Invested: {person.invested}\n"
                f"Description: {person.description}\n"
                f"First Book: {person.first_book}\n"
            )

def open_window(previous_window):
    previous_window.withdraw()
    
    search_window = tk.Toplevel()
    search_window.title("Search")
    search_window.geometry("800x500")

    tk.Label(
        search_window,
        text="Search for a character",
        font=("Times New Roman", 20)
    ).pack(pady=20)

    
    global search_entry, result_list

    search_entry = tk.Entry(search_window, width=30)
    search_entry.pack(pady=20)

    tk.Button(
        search_window,
        text="Search",
        command=search
    ).pack(pady=10)

    result_list = tk.Text(search_window, width=90, height=10)
    result_list.pack(pady=20)
