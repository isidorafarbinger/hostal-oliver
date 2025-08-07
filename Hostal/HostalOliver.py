import tkinter as tk
from tkinter import messagebox

# Funciones de los botones
def listar():
    messagebox.showinfo("Listado", "Habitaciones:\n- Habitación 101\n- Habitación 102\n- Habitación 103")

def crear():
    messagebox.showinfo("Crear", "Formulario de creación de habitación (simulado)")

def borrar():
    messagebox.showinfo("Borrar", "Función para eliminar habitación (simulado)")

def salir():
    ventana.destroy()

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Hostal Oliver")
ventana.geometry("400x450")
ventana.configure(bg="#ffb85c")

# Título
titulo = tk.Label(ventana, text="HOSTAL OLIVER", font=("Helvetica", 18, "bold"), bg="#ffb85c", fg="#2c3e50")
titulo.pack(pady=10)

# Dirección
direccion = tk.Label(ventana, text="📍 Calle Falsa 123, Valparaíso", bg="#ffb85c", font=("Arial", 12))
direccion.pack()

# Estrellas
estrellas = tk.Label(ventana, text="⭐⭐⭐⭐⭐", font=("Arial", 18), fg="gold", bg="#ffb85c")
estrellas.pack(pady=10)

# Botones
def crear_boton(texto, comando):
    return tk.Button(ventana, text=texto, command=comando, width=20, height=2, bg="#ff5c33", fg="white", font=("Arial", 12), activebackground="#ff5c33")

boton_listar = crear_boton("1 - LISTAR", listar)
boton_listar.pack(pady=5)

boton_crear = crear_boton("2 - CREAR", crear)
boton_crear.pack(pady=5)

boton_borrar = crear_boton("3 - BORRAR", borrar)
boton_borrar.pack(pady=5)

boton_salir = crear_boton("4 - SALIR", salir)
boton_salir.pack(pady=5)

# Footer con tu nombre
footer = tk.Label(ventana, text="Desarrollado por Isidora Farbinger Pulgar - 4º Medio Programación", bg="#ffb85c", font=("Arial", 9), fg="gray")
footer.pack(side="bottom", pady=15)

# Ejecutar
ventana.mainloop()
