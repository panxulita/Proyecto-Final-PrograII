import tkinter as tk
from tkinter import ttk, messagebox

from backend.tipos_equipo import (
    registrar_tipo_equipo,
    listar_tipos_equipo,
    actualizar_tipo_equipo,
    eliminar_tipo_equipo
)


def abrir_tipos_equipo():

    ventana = tk.Tk()
    ventana.title("Gestion de tipos de equipo")
    ventana.geometry("700x500")

    tk.Label(
        ventana,
        text="GESTION DE TIPOS DE EQUIPO",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    formulario = tk.Frame(ventana)
    formulario.pack(pady=15)

    tk.Label(
        formulario,
        text="Nombre del tipo"
    ).grid(row=0, column=0, padx=5, pady=5)

    nombre = tk.Entry(formulario, width=35)
    nombre.grid(row=0, column=1, padx=5, pady=5)

    tabla = ttk.Treeview(
        ventana,
        columns=("ID", "Nombre"),
        show="headings"
    )

    tabla.heading("ID", text="ID")
    tabla.heading("Nombre", text="Tipo de equipo")

    tabla.column("ID", width=80, anchor="center")
    tabla.column("Nombre", width=400, anchor="center")

    tabla.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=15
    )

    def cargar_tipos():

        tabla.delete(*tabla.get_children())

        for tipo in listar_tipos_equipo():

            tabla.insert(
                "",
                "end",
                values=(
                    tipo.id,
                    tipo.nombre
                )
            )

    def limpiar():

        nombre.delete(0, tk.END)

        seleccionado = tabla.selection()

        if seleccionado:
            tabla.selection_remove(seleccionado)

    def guardar():

        nombre_tipo = nombre.get().strip()

        if not nombre_tipo:
            messagebox.showerror(
                "Error",
                "Debe ingresar el nombre del tipo de equipo."
            )
            return

        resultado, mensaje = registrar_tipo_equipo(nombre_tipo)

        if resultado:
            messagebox.showinfo("Aviso", mensaje)
            limpiar()
            cargar_tipos()
        else:
            messagebox.showerror("Error", mensaje)

    def seleccionar(evento):

        seleccionado = tabla.selection()

        if seleccionado:

            datos = tabla.item(
                seleccionado[0],
                "values"
            )

            limpiar()
            nombre.insert(0, datos[1])

    def modificar():

        seleccionado = tabla.selection()

        if not seleccionado:
            messagebox.showwarning(
                "Aviso",
                "Seleccione un tipo de equipo para modificar."
            )
            return

        datos = tabla.item(seleccionado[0], "values")
        nombre_tipo = nombre.get().strip()

        if not nombre_tipo:
            messagebox.showerror(
                "Error",
                "Debe ingresar el nombre del tipo de equipo."
            )
            return

        resultado, mensaje = actualizar_tipo_equipo(
            int(datos[0]),
            nombre_tipo
        )

        if resultado:
            messagebox.showinfo("Aviso", mensaje)
            limpiar()
            cargar_tipos()
        else:
            messagebox.showerror("Error", mensaje)

    def eliminar():

        seleccionado = tabla.selection()

        if not seleccionado:
            messagebox.showwarning(
                "Aviso",
                "Seleccione un tipo de equipo para eliminar."
            )
            return

        datos = tabla.item(seleccionado[0], "values")

        confirmar = messagebox.askyesno(
            "Confirmar",
            f"¿Desea eliminar el tipo {datos[1]}?"
        )

        if confirmar:

            resultado, mensaje = eliminar_tipo_equipo(
                int(datos[0])
            )

            if resultado:
                messagebox.showinfo("Aviso", mensaje)
                limpiar()
                cargar_tipos()
            else:
                messagebox.showerror(
                    "No se puede eliminar",
                    mensaje
                )

    def deseleccionar(evento):

        fila = tabla.identify_row(evento.y)

        if fila and fila in tabla.selection():
            tabla.selection_remove(fila)
            limpiar()
            return "break"

    tabla.bind("<<TreeviewSelect>>", seleccionar)
    tabla.bind("<Button-1>", deseleccionar)

    botones = tk.Frame(ventana)
    botones.pack(pady=10)

    tk.Button(
        botones,
        text="Registrar",
        command=guardar
    ).pack(side="left", padx=5)

    tk.Button(
        botones,
        text="Modificar",
        command=modificar
    ).pack(side="left", padx=5)

    tk.Button(
        botones,
        text="Eliminar",
        command=eliminar
    ).pack(side="left", padx=5)

    tk.Button(
        botones,
        text="Limpiar",
        command=limpiar
    ).pack(side="left", padx=5)

    tk.Button(
        botones,
        text="Actualizar lista",
        command=cargar_tipos
    ).pack(side="left", padx=5)

    cargar_tipos()

    ventana.mainloop()


if __name__ == "__main__":
    abrir_tipos_equipo()
