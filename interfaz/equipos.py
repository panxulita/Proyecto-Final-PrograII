import tkinter as tk
from tkinter import ttk, messagebox

from backend.equipos import (
    registrar_equipo,
    listar_equipos,
    actualizar_equipo,
    eliminar_equipo
)

from backend.categorias import listar_categorias
from backend.tipos_equipo import listar_tipos_equipo


def abrir_equipos():

    ventana = tk.Tk()
    ventana.title("Gestion de equipos")
    ventana.geometry("1050x680")

    tk.Label(
        ventana,
        text="GESTION DE EQUIPOS",
        font=("Arial", 16, "bold")
    ).pack(pady=10)

    formulario = tk.Frame(ventana)
    formulario.pack(pady=10)

    nombre = tk.Entry(formulario, width=30)
    precio = tk.Entry(formulario, width=30)
    stock = tk.Entry(formulario, width=30)

    tk.Label(formulario, text="Nombre del equipo").grid(row=0, column=0, padx=5, pady=5)
    nombre.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(formulario, text="Precio diario").grid(row=1, column=0, padx=5, pady=5)
    precio.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(formulario, text="Stock total").grid(row=2, column=0, padx=5, pady=5)
    stock.grid(row=2, column=1, padx=5, pady=5)

    tk.Label(formulario, text="Categoria").grid(row=3, column=0, padx=5, pady=5)

    categoria = ttk.Combobox(
        formulario,
        width=27,
        state="readonly"
    )
    categoria.grid(row=3, column=1, padx=5, pady=5)

    tk.Label(formulario, text="Tipo de equipo").grid(row=4, column=0, padx=5, pady=5)

    tipo = ttk.Combobox(
        formulario,
        width=27,
        state="readonly"
    )
    tipo.grid(row=4, column=1, padx=5, pady=5)

    tabla = ttk.Treeview(
        ventana,
        columns=(
            "ID",
            "Nombre",
            "Categoria",
            "Tipo",
            "Precio",
            "Stock",
            "Disponible"
        ),
        show="headings"
    )

    columnas = (
        "ID",
        "Nombre",
        "Categoria",
        "Tipo",
        "Precio",
        "Stock",
        "Disponible"
    )

    for columna in columnas:
        tabla.heading(columna, text=columna)

    tabla.column("ID", width=45)
    tabla.column("Nombre", width=180)
    tabla.column("Categoria", width=140)
    tabla.column("Tipo", width=130)
    tabla.column("Precio", width=100)
    tabla.column("Stock", width=90)
    tabla.column("Disponible", width=100)

    tabla.pack(fill="both", expand=True, padx=20, pady=15)

    categorias_lista = []
    tipos_lista = []
    tipos_equipos = {}

    def cargar_categorias():

        categorias_lista.clear()
        categorias_lista.extend(listar_categorias())

        categoria["values"] = [
            f"{c.id} - {c.nombre}" for c in categorias_lista
        ]

    def cargar_tipos():

        tipos_lista.clear()
        tipos_lista.extend(listar_tipos_equipo())

        tipo["values"] = [
            f"{t.id} - {t.nombre}" for t in tipos_lista
        ]

    def cargar_equipos():

        tabla.delete(*tabla.get_children())
        tipos_equipos.clear()

        for equipo in listar_equipos():

            tipos_equipos[equipo.id] = equipo.tipo_equipo_id

            tabla.insert(
                "",
                "end",
                values=(
                    equipo.id,
                    equipo.nombre,
                    equipo.categoria.nombre,
                    equipo.tipo_equipo.nombre,
                    str(equipo.precio_diario).rstrip("0").rstrip("."),
                    equipo.stock_total,
                    equipo.stock_disponible
                )
            )

    def limpiar():

        nombre.delete(0, tk.END)
        precio.delete(0, tk.END)
        stock.delete(0, tk.END)
        categoria.set("")
        tipo.set("")

        seleccion = tabla.selection()

        if seleccion:
            tabla.selection_remove(seleccion)

    def obtener_id_tipo():

        if not tipo.get():
            return None

        return int(tipo.get().split(" - ")[0])

    def obtener_id_categoria():

        if not categoria.get():
            return None

        return int(categoria.get().split(" - ")[0])

    def validar_datos():

        nombre_equipo = nombre.get().strip()
        precio_texto = precio.get().strip()
        stock_texto = stock.get().strip()

        if not nombre_equipo:
            messagebox.showerror(
                "Error",
                "Debe ingresar el nombre del equipo."
            )
            return None

        if not precio_texto:
            messagebox.showerror(
                "Error",
                "Debe ingresar el precio diario."
            )
            return None

        if not stock_texto:
            messagebox.showerror(
                "Error",
                "Debe ingresar el stock."
            )
            return None

        if not categoria.get():
            messagebox.showwarning(
                "Aviso",
                "Seleccione una categoría."
            )
            return None

        if not tipo.get():
            messagebox.showwarning(
                "Aviso",
                "Seleccione el tipo de equipo."
            )
            return None

        try:
            precio_equipo = float(precio_texto)
            stock_equipo = int(stock_texto)
            categoria_id = obtener_id_categoria()
            tipo_equipo_id = obtener_id_tipo()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Verifique que el precio y stock sean numéricos válidos."
            )
            return None

        if precio_equipo <= 0:
            messagebox.showerror(
                "Error",
                "El precio debe ser mayor que cero."
            )
            return None

        if stock_equipo < 0:
            messagebox.showerror(
                "Error",
                "El stock no puede ser negativo."
            )
            return None

        return (
            nombre_equipo,
            categoria_id,
            precio_equipo,
            stock_equipo,
            tipo_equipo_id
        )

    def guardar():

        datos = validar_datos()

        if datos is None:
            return

        resultado, mensaje = registrar_equipo(*datos)

        if resultado:
            messagebox.showinfo("Aviso", mensaje)
            limpiar()
            cargar_equipos()
        else:
            messagebox.showerror("Error", mensaje)

    def seleccionar(evento):

        seleccionado = tabla.selection()

        if not seleccionado:
            return

        datos = tabla.item(seleccionado[0], "values")

        limpiar()

        nombre.insert(0, datos[1])
        precio.insert(0, datos[4])
        stock.insert(0, datos[5])

        tipo_id = tipos_equipos.get(int(datos[0]))

        for t in tipos_lista:
            if t.id == tipo_id:
                tipo.set(f"{t.id} - {t.nombre}")
                break

        for c in categorias_lista:
            if c.nombre == datos[2]:
                categoria.set(f"{c.id} - {c.nombre}")
                break

    def modificar():

        seleccionado = tabla.selection()

        if not seleccionado:
            messagebox.showwarning(
                "Aviso",
                "Seleccione un equipo para modificar."
            )
            return

        datos = tabla.item(seleccionado[0], "values")

        datos_nuevos = validar_datos()

        if datos_nuevos is None:
            return

        (
            nombre_equipo,
            categoria_id,
            precio_equipo,
            stock_equipo,
            tipo_equipo_id
        ) = datos_nuevos

        resultado, mensaje = actualizar_equipo(
            int(datos[0]),
            nombre_equipo,
            categoria_id,
            precio_equipo,
            stock_equipo,
            tipo_equipo_id
        )

        if resultado:
            messagebox.showinfo("Aviso", mensaje)
            limpiar()
            cargar_equipos()
        else:
            messagebox.showerror(
                "No se pudo modificar",
                mensaje
            )

    def eliminar():

        seleccionado = tabla.selection()

        if not seleccionado:
            messagebox.showwarning(
                "Aviso",
                "Seleccione un equipo para eliminar."
            )
            return

        datos = tabla.item(seleccionado[0], "values")

        confirmar = messagebox.askyesno(
            "Confirmar",
            f"¿Desea eliminar el equipo {datos[1]}?"
        )

        if confirmar:

            resultado, mensaje = eliminar_equipo(int(datos[0]))

            if resultado:
                messagebox.showinfo("Aviso", mensaje)
                limpiar()
                cargar_equipos()
            else:
                messagebox.showerror(
                    "No se puede eliminar",
                    mensaje
                )

    def actualizar_listas():

        try:
            cargar_categorias()
            cargar_tipos()
            cargar_equipos()

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"No se pudieron actualizar los datos: {error}"
            )

    tabla.bind("<<TreeviewSelect>>", seleccionar)

    def deseleccionar_al_hacer_clic(event):

        fila = tabla.identify_row(event.y)

        if fila and fila in tabla.selection():
            tabla.selection_remove(fila)
            limpiar()
            return "break"

    tabla.bind("<Button-1>", deseleccionar_al_hacer_clic)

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
        command=actualizar_listas
    ).pack(side="left", padx=5)

    actualizar_listas()

    ventana.mainloop()


if __name__ == "__main__":
    abrir_equipos()
