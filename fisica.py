import customtkinter as ctk
from tkinter import messagebox  # Para las alertas

# Configuración inicial
ctk.set_appearance_mode("dark")  # Modo oscuro
ctk.set_default_color_theme("blue")  # Tema de color

# Crear la ventana principal
ventana = ctk.CTk()
ventana.title("Simulación de Circuitos Eléctricos")
ventana.geometry("400x400")
ventana.resizable(False, False)


# ---- Función para mostrar y ocultar campos ---- #
def mostrar_campos(opcion):
    # Ocultar todos los campos
    label_resistencia.place_forget()
    entrada_resistencia.place_forget()
    label_voltaje.place_forget()
    entrada_voltaje.place_forget()
    label_corriente.place_forget()
    entrada_corriente.place_forget()

    # Mostrar los campos correspondientes según la opción
    if opcion == "intensidad":
        label_resistencia.place(x=20, y=80)
        entrada_resistencia.place(x=200, y=80)
        label_voltaje.place(x=20, y=130)
        entrada_voltaje.place(x=200, y=130)
    elif opcion == "voltaje":
        label_resistencia.place(x=20, y=80)
        entrada_resistencia.place(x=200, y=80)
        label_corriente.place(x=20, y=130)
        entrada_corriente.place(x=200, y=130)
    elif opcion == "resistencia":
        label_voltaje.place(x=20, y=80)
        entrada_voltaje.place(x=200, y=80)
        label_corriente.place(x=20, y=130)
        entrada_corriente.place(x=200, y=130)
    elif opcion == "inicio":
        label_resistencia.place(x=20, y=80)
        entrada_resistencia.place(x=200, y=80)
        label_voltaje.place(x=20, y=130)
        entrada_voltaje.place(x=200, y=130)
        label_corriente.place(x=20, y=180)
        entrada_corriente.place(x=200, y=180)


# ---- Etiquetas y entradas para los formularios ---- #
# Resistencia
label_resistencia = ctk.CTkLabel(
    ventana, text="Resistencia (Ohmios):", font=("Arial", 12), text_color="white"
)
entrada_resistencia = ctk.CTkEntry(
    ventana,
    width=160,
    height=30,
    font=("Arial", 12),
    fg_color="white",
    text_color="black",
)

# Voltaje
label_voltaje = ctk.CTkLabel(
    ventana, text="Voltaje (Voltios):", font=("Arial", 12), text_color="white"
)
entrada_voltaje = ctk.CTkEntry(
    ventana,
    width=160,
    height=30,
    font=("Arial", 12),
    fg_color="white",
    text_color="black",
)

# Corriente
label_corriente = ctk.CTkLabel(
    ventana, text="Corriente (Amperios):", font=("Arial", 12), text_color="white"
)
entrada_corriente = ctk.CTkEntry(
    ventana,
    width=160,
    height=30,
    font=("Arial", 12),
    fg_color="white",
    text_color="black",
)

# Mostrar todos los campos al inicio
label_resistencia.place(x=20, y=80)
entrada_resistencia.place(x=200, y=80)
label_voltaje.place(x=20, y=130)
entrada_voltaje.place(x=200, y=130)
label_corriente.place(x=20, y=180)
entrada_corriente.place(x=200, y=180)

# ---- Botones para seleccionar la opción ---- #
boton_intensidad = ctk.CTkButton(
    ventana,
    text="Intensidad",
    command=lambda: mostrar_campos("intensidad"),
    fg_color="#1E90FF",
    text_color="white",
    font=("Arial", 12),
    width=100,
    height=30,
)
boton_intensidad.place(x=20, y=20)

boton_voltaje = ctk.CTkButton(
    ventana,
    text="Voltaje",
    command=lambda: mostrar_campos("voltaje"),
    fg_color="#32CD32",
    text_color="white",
    font=("Arial", 12),
    width=100,
    height=30,
)
boton_voltaje.place(x=140, y=20)

# Botón Resistencia
boton_resistencia = ctk.CTkButton(
    ventana,
    text="Resistencia",
    command=lambda: mostrar_campos("resistencia"),
    fg_color="#FFA500",
    text_color="white",
    font=("Arial", 12),
    width=100,
    height=30,
)
boton_resistencia.place(x=260, y=20)  # Posición correcta

# Botón Inicio
boton_inicio = ctk.CTkButton(
    ventana,
    text="Inicio",
    command=lambda: mostrar_campos("inicio"),
    fg_color="#FFA500",
    text_color="white",
    font=("Arial", 12),
    width=100,
    height=30,
)
boton_inicio.place(x=140, y=230)  # Coordenadas ajustadas


# ---- Función para calcular la Ley de Ohm ---- #
def calcular_ohm():
    try:
        resistencia = entrada_resistencia.get()
        voltaje = entrada_voltaje.get()
        corriente = entrada_corriente.get()

        valores = [resistencia, voltaje, corriente]
        valores_ingresados = sum(bool(valor) for valor in valores)

        if valores_ingresados < 2:
            messagebox.showwarning(
                "Advertencia", "Por favor, ingrese al menos dos valores."
            )
        elif valores_ingresados == 3:
            messagebox.showwarning(
                "Advertencia",
                "Por favor, ingrese solo dos valores para calcular el tercero.",
            )
        else:
            if resistencia and voltaje:
                resistencia, voltaje = float(resistencia), float(voltaje)
                if resistencia != 0:
                    corriente = voltaje / resistencia
                    messagebox.showinfo(
                        "Resultado", f"La corriente es: {corriente:.2f} A"
                    )
                else:
                    messagebox.showerror("Error", "La resistencia no puede ser 0.")
            elif resistencia and corriente:
                resistencia, corriente = float(resistencia), float(corriente)
                voltaje = resistencia * corriente
                messagebox.showinfo("Resultado", f"El voltaje es: {voltaje:.2f} V")
            elif voltaje and corriente:
                voltaje, corriente = float(voltaje), float(corriente)
                if corriente != 0:
                    resistencia = voltaje / corriente
                    messagebox.showinfo(
                        "Resultado", f"La resistencia es: {resistencia:.2f} Ω"
                    )
                else:
                    messagebox.showerror("Error", "La corriente no puede ser 0.")
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingrese valores numéricos válidos.")


# ---- Botón para calcular ---- #
boton_calcular = ctk.CTkButton(
    ventana,
    text="Calcular",
    command=calcular_ohm,
    fg_color="#FFA042",
    text_color="black",
    font=("Arial", 12),
    width=160,
    height=40,
)
boton_calcular.place(x=120, y=300)

# ---- Iniciar la aplicación ---- #
ventana.mainloop()
