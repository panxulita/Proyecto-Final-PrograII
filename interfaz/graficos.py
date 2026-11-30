
from collections import Counter
import tkinter as tk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.ticker import MaxNLocator

from backend.arriendos import listar_historial_arriendos


def abrir_graficos():

    ventana = tk.Toplevel()
    ventana.title("Estadísticas de arriendos")
    ventana.geometry("1050x750")
    ventana.minsize(850, 600)

    titulo = tk.Label(
        ventana,
        text="ESTADÍSTICAS DE ARRIENDOS",
        font=("Arial", 18, "bold")
    )
    titulo.pack(pady=15)

    arriendos = listar_historial_arriendos()

    conteo_categorias = Counter()
    conteo_equipos = Counter()

    for arriendo in arriendos:
        categoria = arriendo.equipo.categoria.nombre
        equipo = arriendo.equipo.nombre

        conteo_categorias[categoria] += 1
        conteo_equipos[equipo] += 1

    figura = Figure(figsize=(10, 7), dpi=100)

    grafico = figura.add_subplot(211)

    # Gráfico de arriendos por categoría
    if conteo_categorias:

        categorias = sorted(conteo_categorias.items())

        nombres = [item[0] for item in categorias]
        cantidades = [item[1] for item in categorias]

        barras = grafico.barh(nombres, cantidades)

        grafico.set_title(
            "Arriendos por categoría",
            fontsize=13,
            fontweight="bold"
        )

        grafico.set_xlabel("Cantidad de arriendos")
        grafico.set_ylabel("Categoría")
        grafico.xaxis.set_major_locator(MaxNLocator(integer=True))
        grafico.set_xlim(0, max(cantidades) * 1.25)

        for barra, cantidad in zip(barras, cantidades):
            grafico.text(
                barra.get_width() + 0.05,
                barra.get_y() + barra.get_height() / 2,
                str(cantidad),
                va="center",
                fontweight="bold"
            )

    else:
        grafico.text(
            0.5, 0.5,
            "No hay arriendos registrados",
            ha="center",
            va="center"
        )

    grafico2 = figura.add_subplot(212)

    # Gráfico de equipos más arrendados
    if conteo_equipos:

        equipos = sorted(conteo_equipos.items())

        nombres_equipos = [item[0] for item in equipos]
        cantidades_equipos = [item[1] for item in equipos]

        barras = grafico2.barh(
            nombres_equipos,
            cantidades_equipos
        )

        grafico2.set_title(
            "Equipos más arrendados",
            fontsize=13,
            fontweight="bold"
        )

        grafico2.set_xlabel("Cantidad de arriendos")
        grafico2.set_ylabel("Equipo")
        grafico2.xaxis.set_major_locator(MaxNLocator(integer=True))
        grafico2.set_xlim(0, max(cantidades_equipos) * 1.25)

        for barra, cantidad in zip(barras, cantidades_equipos):
            grafico2.text(
                barra.get_width() + 0.05,
                barra.get_y() + barra.get_height() / 2,
                str(cantidad),
                va="center",
                fontweight="bold"
            )

    else:
        grafico2.text(
            0.5, 0.5,
            "No hay arriendos registrados",
            ha="center",
            va="center"
        )

    figura.tight_layout(pad=3)

    canvas = FigureCanvasTkAgg(
        figura,
        master=ventana
    )

    canvas.draw()

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True,
        padx=20,
        pady=15
    )


if __name__ == "__main__":

    root = tk.Tk()
    root.withdraw()

    abrir_graficos()

    root.mainloop()
