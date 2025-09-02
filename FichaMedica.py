import tkinter as tk
from tkinter import ttk, messagebox

# Diccionario donde se guardarán los registros (simulando base de datos)
registros = {}

# Función para guardar un registro
def guardar():
    rut = entry_rut.get().strip()
    if not rut:
        messagebox.showwarning("Error", "El RUT es obligatorio")
        return
    
    ficha = {
        "rut": rut,
        "nombres": entry_nombres.get(),
        "apellidos": entry_apellidos.get(),
        "direccion": entry_direccion.get(),
        "ciudad": entry_ciudad.get(),
        "telefono": entry_telefono.get(),
        "email": entry_email.get(),
        "fechaNacimiento": entry_fecha.get(),
        "estadoCivil": combo_estado.get(),
        "comentarios": entry_comentarios.get("1.0", tk.END).strip()
    }

    if rut in registros:
        if not messagebox.askyesno("Confirmar", "El RUT ya existe. ¿Desea sobrescribirlo?"):
            return
    
    registros[rut] = ficha
    actualizar_tabla()
    messagebox.showinfo("Éxito", "Registro guardado correctamente")
    limpiar()

# Función para limpiar el formulario
def limpiar():
    entry_rut.delete(0, tk.END)
    entry_nombres.delete(0, tk.END)
    entry_apellidos.delete(0, tk.END)
    entry_direccion.delete(0, tk.END)
    entry_ciudad.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_fecha.delete(0, tk.END)
    combo_estado.set("Soltero")
    entry_comentarios.delete("1.0", tk.END)

# Función para cerrar la aplicación
def cerrar():
    ventana.destroy()

# Función para actualizar la tabla
def actualizar_tabla(filtro_apellido=""):
    for fila in tabla.get_children():
        tabla.delete(fila)

    for ficha in registros.values():
        if filtro_apellido.lower() in ficha["apellidos"].lower():
            tabla.insert("", tk.END, values=(
                ficha["rut"],
                ficha["nombres"],
                ficha["apellidos"],
                ficha["ciudad"],
                ficha["telefono"],
                ficha["email"]
            ))

# Función para buscar
def buscar(*args):
    apellido = entry_buscar.get().strip()
    actualizar_tabla(apellido)


# ---------------- INTERFAZ ----------------
ventana = tk.Tk()
ventana.title("Ficha Médica")
ventana.geometry("800x700")

# Formulario
frame_form = tk.Frame(ventana, padx=10, pady=10)
frame_form.pack(fill="x")

tk.Label(frame_form, text="RUT:").grid(row=0, column=0, sticky="w")
entry_rut = tk.Entry(frame_form, width=30)
entry_rut.grid(row=0, column=1)

tk.Label(frame_form, text="Nombres:").grid(row=1, column=0, sticky="w")
entry_nombres = tk.Entry(frame_form, width=30)
entry_nombres.grid(row=1, column=1)

tk.Label(frame_form, text="Apellidos:").grid(row=2, column=0, sticky="w")
entry_apellidos = tk.Entry(frame_form, width=30)
entry_apellidos.grid(row=2, column=1)

tk.Label(frame_form, text="Dirección:").grid(row=3, column=0, sticky="w")
entry_direccion = tk.Entry(frame_form, width=30)
entry_direccion.grid(row=3, column=1)

tk.Label(frame_form, text="Ciudad:").grid(row=4, column=0, sticky="w")
entry_ciudad = tk.Entry(frame_form, width=30)
entry_ciudad.grid(row=4, column=1)

tk.Label(frame_form, text="Teléfono:").grid(row=5, column=0, sticky="w")
entry_telefono = tk.Entry(frame_form, width=30)
entry_telefono.grid(row=5, column=1)

tk.Label(frame_form, text="Email:").grid(row=6, column=0, sticky="w")
entry_email = tk.Entry(frame_form, width=30)
entry_email.grid(row=6, column=1)

tk.Label(frame_form, text="Fecha de Nacimiento:").grid(row=7, column=0, sticky="w")
entry_fecha = tk.Entry(frame_form, width=30)
entry_fecha.grid(row=7, column=1)

tk.Label(frame_form, text="Estado Civil:").grid(row=8, column=0, sticky="w")
combo_estado = ttk.Combobox(frame_form, values=["Soltero", "Casado", "Divorciado", "Viudo"], state="readonly")
combo_estado.grid(row=8, column=1)
combo_estado.set("Soltero")

tk.Label(frame_form, text="Comentarios:").grid(row=9, column=0, sticky="nw")
entry_comentarios = tk.Text(frame_form, width=30, height=5)
entry_comentarios.grid(row=9, column=1)

# Botones
frame_botones = tk.Frame(ventana, pady=10)
frame_botones.pack()

btn_guardar = tk.Button(frame_botones, text="Guardar", bg="#4CAF50", fg="white", command=guardar)
btn_guardar.grid(row=0, column=0, padx=5)

btn_limpiar = tk.Button(frame_botones, text="Limpiar", bg="#f39c12", fg="white", command=limpiar)
btn_limpiar.grid(row=0, column=1, padx=5)

btn_cerrar = tk.Button(frame_botones, text="Cerrar", bg="#e74c3c", fg="white", command=cerrar)
btn_cerrar.grid(row=0, column=2, padx=5)

# Buscar y tabla
frame_tabla = tk.Frame(ventana, padx=10, pady=10)
frame_tabla.pack(fill="both", expand=True)

tk.Label(frame_tabla, text="Buscar por Apellido:").pack(anchor="w")
entry_buscar = tk.Entry(frame_tabla)
entry_buscar.pack(anchor="w", pady=5)
entry_buscar.bind("<KeyRelease>", buscar)

tabla = ttk.Treeview(frame_tabla, columns=("RUT", "Nombres", "Apellidos", "Ciudad", "Teléfono", "Email"), show="headings")
tabla.heading("RUT", text="RUT")
tabla.heading("Nombres", text="Nombres")
tabla.heading("Apellidos", text="Apellidos")
tabla.heading("Ciudad", text="Ciudad")
tabla.heading("Teléfono", text="Teléfono")
tabla.heading("Email", text="Email")
tabla.pack(fill="both", expand=True)

ventana.mainloop()
