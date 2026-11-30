from collections import Counter
import tkinter as tk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.ticker import MaxNLocator

from backend.arriendos import listar_historial_arriendos


def abrir_graficos():

    ventana = tk.Toplevel()
    ventana.title("Estadísticas de arriendos")
    ventana.geometry("1050x850")
    ventana.minsize(850, 650)

    titulo = tk.Label(
        ventana,
        text="ESTADÍSTICAS DE ARRIENDOS",
        font=("Arial", 18, "bold")
    )
    titulo.pack(pady=15)

    arriendos = listar_historial_arriendos()

    conteo_categorias = Counter()
    conteo_equipos = Counter()
    conteo_tipos = Counter()

    for arriendo in arriendos:

        equipo = arriendo.equipo

        conteo_categorias[equipo.categoria.nombre] += 1
        conteo_equipos[equipo.nombre] += 1
        conteo_tipos[equipo.tipo_equipo.nombre] += 1

    figura = Figure(figsize=(10, 10), dpi=100)

    def crear_grafico(posicion, datos, titulo_grafico, etiqueta):

        grafico = figura.add_subplot(posicion)

        if datos:

            elementos = sorted(
                datos.items(),
                key=lambda item: item[1]
            )

            nombres = [item[0] for item in elementos]
            cantidades = [item[1] for item in elementos]

            barras = grafico.barh(nombres, cantidades)

            grafico.set_title(
                titulo_grafico,
                fontsize=13,
                fontweight="bold"
            )

            grafico.set_xlabel(etiqueta)
            grafico.xaxis.set_major_locator(
                MaxNLocator(integer=True)
            )

            grafico.set_xlim(
                0,
                max(cantidades) * 1.25
            )

            grafico.tick_params(axis="y", labelsize=9)

            for barra, cantidad in zip(barras, cantidades):

                grafico.text(
                    barra.get_width() + 0.05,
                    barra.get_y() + barra.get_height() / 2,
                    str(cantidad),
                    va="center",
                    fontweight="bold"
                )

        else:

            grafico.set_title(
                titulo_grafico,
                fontsize=13,
                fontweight="bold"
            )

            grafico.text(
                0.5,
                0.5,
                "No hay arriendos registrados",
                ha="center",
                va="center",
                transform=grafico.transAxes
            )

            grafico.set_xticks([])
            grafico.set_yticks([])

    crear_grafico(
        311,
        conteo_categorias,
        "Arriendos por categoría",
        "Cantidad de arriendos"
    )

    crear_grafico(
        312,
        conteo_tipos,
        "Arriendos por tipo de equipo",
        "Cantidad de arriendos"
    )

    crear_grafico(
        313,
        conteo_equipos,
        "Equipos más arrendados",
        "Cantidad de arriendos"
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
