import tkinter as tk

from Character import Character_list

vin = Character_list("Vin", 17, "Scadrial", True, "Main protagonist of Mistborn series.")
elend = Character_list("Elend", 20, "Scadrial", True, "Nobleman who becomes king and Vin's love interest.")
sazed = Character_list("Sazed", 30, "Scadrial", True, "Keeper of Terris knowledge and a powerful Feruchemist.")
kelsier = Character_list("Kelsier", 28, "Scadrial", True, "The Survivor, a charismatic Mistborn and leader of the rebellion.")
characters = [vin, elend, sazed, kelsier]

def open_window_mistborn(previous_window):
    empire = tk.Toplevel()
    empire.title("Mistborn Characters")
    empire.geometry("500x400")

    label = tk.Label(empire, text = "Mistborn Characters", font = ("Times New Roman", 20))
    label.pack(pady=20)

    def vin_click():
        label.config(text=f"Name: {vin.name}\nAge: {vin.age}\nPlanet: {vin.planet}\nInvested: {vin.invested}\nDescription: {vin.discritpion}")
    
    tk.Button(empire, text = "Vin", command = vin_click).pack(pady=5)

    def on_close():
        previous_window.deiconify() 
        empire.destroy()

    empire.protocol("WM_DELETE_WINDOW", on_close)