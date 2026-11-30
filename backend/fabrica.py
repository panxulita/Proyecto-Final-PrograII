
from abc import ABC, abstractmethod
from modelos import Equipo


class FabricaEquipo(ABC):

    @abstractmethod
    def crear_equipo(self, nombre, categoria_id,
                     precio_diario, stock_total):
        pass


class FabricaBalon(FabricaEquipo):

    def crear_equipo(self, nombre, categoria_id,
                     precio_diario, stock_total):

        return Equipo(
            nombre=nombre,
            tipo_equipo="balon",
            categoria_id=categoria_id,
            precio_diario=precio_diario,
            stock_total=stock_total,
            stock_disponible=stock_total
        )


class FabricaRaqueta(FabricaEquipo):

    def crear_equipo(self, nombre, categoria_id,
                     precio_diario, stock_total):

        return Equipo(
            nombre=nombre,
            tipo_equipo="raqueta",
            categoria_id=categoria_id,
            precio_diario=precio_diario,
            stock_total=stock_total,
            stock_disponible=stock_total
        )


class FabricaPesa(FabricaEquipo):

    def crear_equipo(self, nombre, categoria_id,
                     precio_diario, stock_total):

        return Equipo(
            nombre=nombre,
            tipo_equipo="pesa",
            categoria_id=categoria_id,
            precio_diario=precio_diario,
            stock_total=stock_total,
            stock_disponible=stock_total
        )


def obtener_fabrica(tipo_equipo):

    fabricas = {
        "balon": FabricaBalon,
        "raqueta": FabricaRaqueta,
        "pesa": FabricaPesa
    }

    tipo = tipo_equipo.strip().lower()

    if tipo not in fabricas:
        raise ValueError("Tipo de equipo no reconocido.")

    return fabricas[tipo]()
