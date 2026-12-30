
import tkinter as tk
from tkinter import messagebox
from engineering import (
    concrete_volume,
    rebar_weight,
    rectangle_area
)

root = tk.Tk()
root.title("Civil Engineering Toolkit")
root.geometry("500x450")
root.resizable(False, False)

root.configure(bg="#172333")

title = tk.Label(
    root,
    text="CIVIL ENGINEERING TOOLKIT",
    font=("Arial", 17, "bold"),
    bg="#172333",
    fg="white"
)
title.pack(pady=25)

choice = tk.StringVar(value="Concrete Volume")

options = [
    "Concrete Volume",
    "Rebar Weight",
    "Rectangle Area"
]

menu = tk.OptionMenu(root, choice, *options)
menu.config(font=("Arial", 11))
menu.pack(pady=10)

entries = []

for label in ["Length / Diameter (m or mm)",
              "Width / Length (m)",
              "Height (m)"]:
    tk.Label(
        root, text=label,
        bg="#172333", fg="white"
    ).pack(pady=4)

    entry = tk.Entry(root, font=("Arial", 12))
    entry.pack()
    entries.append(entry)


def calculate():
    try:
        values = [float(e.get()) for e in entries]
        selected = choice.get()

        if selected == "Concrete Volume":
            result = concrete_volume(*values)

        elif selected == "Rebar Weight":
            result = rebar_weight(values[0], values[1])

        else:
            result = rectangle_area(values[0], values[1])

        unit = {
            "Concrete Volume": "m³",
            "Rebar Weight": "kg",
            "Rectangle Area": "m²"
        }

        messagebox.showinfo(
            "Calculation Result",
            f"Result: {result:.3f} {unit[selected]}"
        )

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))


button = tk.Button(
    root,
    text="CALCULATE",
    command=calculate,
    font=("Arial", 12, "bold"),
    bg="#2585D8",
    fg="white",
    padx=25,
    pady=10
)
button.pack(pady=25)

root.mainloop()
