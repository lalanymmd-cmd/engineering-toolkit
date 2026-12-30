
import tkinter as tk
from tkinter import ttk, messagebox

APP_TITLE = "Civil Engineering Toolkit V2"

root = tk.Tk()
root.title(APP_TITLE)
root.geometry("760x620")
root.minsize(700, 560)
root.configure(bg="#172333")

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "TCombobox",
    padding=7,
    font=("Arial", 11)
)

calculations = {
    "Concrete Volume": (
        ["Length (m)", "Width (m)", "Height (m)"],
        "m³"
    ),
    "Foundation Concrete": (
        ["Length (m)", "Width (m)", "Thickness (m)"],
        "m³"
    ),
    "Slab Concrete": (
        ["Length (m)", "Width (m)", "Thickness (m)"],
        "m³"
    ),
    "Beam / Column Concrete": (
        ["Length (m)", "Width (m)", "Height (m)"],
        "m³"
    ),
    "Rebar Weight": (
        ["Diameter (mm)", "Length per bar (m)", "Number of bars"],
        "kg"
    ),
    "Rectangle Area": (
        ["Length (m)", "Width (m)", "Unused"],
        "m²"
    )
}

history = []

header = tk.Label(
    root,
    text="CIVIL ENGINEERING TOOLKIT",
    font=("Arial", 23, "bold"),
    bg="#172333",
    fg="white"
)
header.pack(pady=(20, 5))

subtitle = tk.Label(
    root,
    text="Professional Engineering Calculators | Version 2.0",
    font=("Arial", 10),
    bg="#172333",
    fg="#9FB4C8"
)
subtitle.pack(pady=(0, 20))

panel = tk.Frame(root, bg="#24364B", padx=25, pady=20)
panel.pack(fill="x", padx=35)

tk.Label(
    panel,
    text="SELECT CALCULATOR",
    font=("Arial", 11, "bold"),
    bg="#24364B",
    fg="white"
).pack(anchor="w")

choice = tk.StringVar(value="Concrete Volume")

menu = ttk.Combobox(
    panel,
    textvariable=choice,
    values=list(calculations.keys()),
    state="readonly",
    font=("Arial", 12)
)
menu.pack(fill="x", pady=10)

fields = []
labels = []

for i in range(3):
    label = tk.Label(
        panel,
        text="",
        font=("Arial", 10),
        bg="#24364B",
        fg="white"
    )
    label.pack(anchor="w", pady=(8, 3))
    labels.append(label)

    entry = tk.Entry(
        panel,
        font=("Arial", 12),
        bg="#F1F5F9",
        fg="#172333",
        relief="flat"
    )
    entry.pack(fill="x", ipady=7)
    fields.append(entry)


def update_fields(event=None):
    names, unit = calculations[choice.get()]

    for i in range(3):
        labels[i].config(text=names[i])
        fields[i].delete(0, tk.END)

        if names[i] == "Unused":
            fields[i].config(state="disabled")
        else:
            fields[i].config(state="normal")


def calculate():
    try:
        selected = choice.get()
        values = []

        for i in range(3):
            if calculations[selected][0][i] == "Unused":
                values.append(0)
            else:
                value = float(fields[i].get())

                if value <= 0:
                    raise ValueError(
                        "All entered values must be positive."
                    )

                values.append(value)

        a, b, c = values

        if selected == "Rebar Weight":
            result = (a ** 2 / 162) * b * c

        elif selected == "Rectangle Area":
            result = a * b

        else:
            result = a * b * c

        unit = calculations[selected][1]

        result_text = f"{result:,.3f} {unit}"

        output.config(text=result_text)

        record = f"{selected}: {result_text}"
        history.append(record)
        history_list.insert(tk.END, record)

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))


menu.bind("<<ComboboxSelected>>", update_fields)

calculate_button = tk.Button(
    root,
    text="CALCULATE",
    command=calculate,
    font=("Arial", 13, "bold"),
    bg="#2585D8",
    fg="white",
    activebackground="#176BB5",
    relief="flat",
    padx=30,
    pady=12,
    cursor="hand2"
)
calculate_button.pack(pady=18)

output = tk.Label(
    root,
    text="Result will appear here",
    font=("Arial", 17, "bold"),
    bg="#172333",
    fg="#48D597"
)
output.pack(pady=5)

tk.Label(
    root,
    text="CALCULATION HISTORY",
    font=("Arial", 10, "bold"),
    bg="#172333",
    fg="white"
).pack(pady=(12, 5))

history_list = tk.Listbox(
    root,
    height=5,
    font=("Arial", 10),
    bg="#24364B",
    fg="white",
    relief="flat"
)
history_list.pack(fill="both", padx=35, pady=(0, 15))

update_fields()

root.mainloop()
