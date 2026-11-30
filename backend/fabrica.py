from abc import ABC, abstractmethod
from modelos import Equipo


class FabricaEquipo(ABC):

    @abstractmethod
    def crear_equipo(
        self,
        nombre,
        categoria_id,
        tipo_equipo_id,
        precio_diario,
        stock_total
    ):
        pass


class FabricaEquipoDeportivo(FabricaEquipo):

    def crear_equipo(
        self,
        nombre,
        categoria_id,
        tipo_equipo_id,
        precio_diario,
        stock_total
    ):

        return Equipo(
            nombre=nombre,
            categoria_id=categoria_id,
            tipo_equipo_id=tipo_equipo_id,
            precio_diario=precio_diario,
            stock_total=stock_total,
            stock_disponible=stock_total
        )


def obtener_fabrica(tipo_equipo_id):

    if not isinstance(tipo_equipo_id, int) or tipo_equipo_id <= 0:
        raise ValueError("Tipo de equipo no válido.")

    return FabricaEquipoDeportivo()
