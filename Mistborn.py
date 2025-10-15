import tkinter as tk

from Character import Character_list



vin = Character_list("Vin", 17, "Scadrial", True, "Main protagonist of Mistborn series.", "Mistborn: The Final Empire")
elend = Character_list("Elend", 20, "Scadrial", True, "Nobleman who becomes king and Vin's love interest." ,"Mistborn: The Final Empire")
sazed = Character_list("Sazed", 30, "Scadrial", True, "Keeper of Terris knowledge and a powerful Feruchemist." ,"Mistborn: The Final Empire")
kelsier = Character_list("Kelsier", 28, "Scadrial", True, "The Survivor, a charismatic Mistborn and leader of the rebellion.", "Mistborn: The Final Empire")
dockson = Character_list("Dockson", 35, "Scadrial", False, "Kelsier's best and crewmate member.", "Mistborn: The Final Empire")
ham = Character_list("Ham", 40, "Scadrial", True, "Crewmate and friend of Kelsier.", "Mistborn: The Final Empire")
clubs = Character_list("Clubs", 25, "Scadrial", True, "Crewmate and friend of Kelsier.", "Mistborn: The Final Empire")
breeze = Character_list("Breeze", 32, "Scadrial", True, "Crewmate and friend of Kelsier.", "Mistborn: The Final Empire")
spook = Character_list("Spook", 18, "Scadrial", True, "Crewmate and friend of Kelsier.", "Mistborn: The Final Empire")
marsh = Character_list("Marsh", 30, "Scadrial", True, "Kelsier's brother.", "Mistborn: The Final Empire")
the_lord_ruler = Character_list("The Lord Ruler", 1000, "Scadrial", True, "The immortal tyrant ruling the Final Empire.", "Mistborn: The Final Empire")


characters = [vin, elend, sazed, kelsier, dockson, ham, clubs, breeze, spook, marsh, the_lord_ruler]
























"""
def open_window_mistborn(previous_window):
    empire = tk.Toplevel()
    empire.title("Mistborn Characters")
    empire.geometry("500x400")

    label = tk.Label(empire, text = "Mistborn Characters", font = ("Times New Roman", 20))
    label.pack(pady=20)

    def vin_click():
        label.config(text = f"Name: {vin.name}\nAge: {vin.age}\nPlanet: {vin.planet}\nInvested: {vin.invested}\nDescription: {vin.description}")
    
    tk.Button(empire, text = "Vin", command = vin_click).pack(pady=5)

    def on_close():
        previous_window.deiconify() 
        empire.destroy()

    empire.protocol("WM_DELETE_WINDOW", on_close)
    """