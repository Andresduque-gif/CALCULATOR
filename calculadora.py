
import tkinter as tk
import math

# Valores de los botones
button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "x"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

# Ventana principal
root = tk.Tk()
root.title("Calculadora")
root.geometry("360x520")
root.configure(bg="#1e1e1e")

# Variable para mostrar los valores
display_var = tk.StringVar()

# Pantalla de la calculadora
display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 28),
    bd=0,
    bg="#2d2d2d",
    fg="#ffffff",
    justify="right"
)

display.grid(
    row=0,
    column=0,
    columnspan=4,
    sticky="nsew",
    padx=10,
    pady=10,
    ipadx=8,
    ipady=25
)

# Configuración de filas y columnas
for i in range(6):
    root.rowconfigure(i, weight=1)

for i in range(4):
    root.columnconfigure(i, weight=1)


# Función para los botones
def press(value):

    current = display_var.get()

    if value == "AC":
        display_var.set("")

    elif value == "=":
        try:
            expression = current.replace("x", "*").replace("÷", "/")
            result = eval(expression)
            display_var.set(str(result))

        except:
            display_var.set("Error")

    elif value == "√":
        try:
            result = math.sqrt(float(current))
            display_var.set(str(result))

        except:
            display_var.set("Error")

    elif value == "+/-":
        try:
            result = float(current) * -1
            display_var.set(str(result))

        except:
            display_var.set("Error")

    elif value == "%":
        try:
            result = float(current) / 100
            display_var.set(str(result))

        except:
            display_var.set("Error")

    else:
        display_var.set(current + value)


# Crear los botones
for row_index, row in enumerate(button_values):

    for column_index, value in enumerate(row):

        button = tk.Button(
            root,
            text=value,
            font=("Arial", 18),
            bg="#3a3a3a",
            fg="#ffffff",
            activebackground="#505050",
            activeforeground="#ffffff",
            bd=0,
            command=lambda value=value: press(value)
        )

        button.grid(
            row=row_index + 1,
            column=column_index,
            sticky="nsew",
            padx=5,
            pady=5
        )


# Ejecutar la ventana
root.mainloop()
