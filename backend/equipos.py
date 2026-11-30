from decimal import Decimal, InvalidOperation

from conexion import Session
from modelos import Equipo, Categoria, TipoEquipo
from backend.fabrica import obtener_fabrica
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import joinedload


def registrar_equipo(nombre, categoria_id, precio_diario,
                     stock_total, tipo_equipo_id):

    if not isinstance(nombre, str):
        return False, "El nombre del equipo no es válido."

    nombre = nombre.strip()

    if not nombre:
        return False, "El nombre del equipo es obligatorio."

    try:
        precio_diario = Decimal(str(precio_diario))
        stock_total = int(stock_total)
        categoria_id = int(categoria_id)
        tipo_equipo_id = int(tipo_equipo_id)
    except (ValueError, TypeError, InvalidOperation):
        return False, "Verifique que los datos ingresados sean válidos."

    if precio_diario <= 0:
        return False, "El precio diario debe ser mayor que cero."

    if stock_total < 0:
        return False, "El stock no puede ser negativo."

    if categoria_id <= 0 or tipo_equipo_id <= 0:
        return False, "Seleccione una categoría y un tipo válidos."

    try:
        with Session.begin() as sesion:

            categoria = sesion.get(Categoria, categoria_id)
            tipo_equipo = sesion.get(TipoEquipo, tipo_equipo_id)

            if categoria is None:
                return False, "La categoría seleccionada no existe."

            if tipo_equipo is None:
                return False, "El tipo de equipo seleccionado no existe."

            fabrica = obtener_fabrica(tipo_equipo_id)

            nuevo_equipo = fabrica.crear_equipo(
                nombre,
                categoria_id,
                tipo_equipo_id,
                precio_diario,
                stock_total
            )

            sesion.add(nuevo_equipo)

        return True, "Equipo registrado correctamente."

    except (IntegrityError, SQLAlchemyError):
        return False, "Error al registrar el equipo en la base de datos."

    except (ValueError, TypeError):
        return False, "No se pudo registrar el equipo. Verifique los datos."


def listar_equipos():

    with Session() as sesion:

        equipos = (
            sesion.query(Equipo)
            .options(
                joinedload(Equipo.categoria),
                joinedload(Equipo.tipo_equipo)
            )
            .order_by(Equipo.id)
            .all()
        )

        return equipos


def buscar_equipo(id_equipo):

    with Session() as sesion:

        equipo = (
            sesion.query(Equipo)
            .options(
                joinedload(Equipo.categoria),
                joinedload(Equipo.tipo_equipo)
            )
            .filter(Equipo.id == id_equipo)
            .first()
        )

        return equipo


def actualizar_equipo(id_equipo, nombre, categoria_id,
                      precio_diario, stock_total, tipo_equipo_id):

    if not isinstance(nombre, str):
        return False, "El nombre del equipo no es válido."

    nombre = nombre.strip()

    if not nombre:
        return False, "El nombre del equipo es obligatorio."

    try:
        precio_diario = Decimal(str(precio_diario))
        stock_total = int(stock_total)
        categoria_id = int(categoria_id)
        tipo_equipo_id = int(tipo_equipo_id)
    except (ValueError, TypeError, InvalidOperation):
        return False, "Verifique que los datos ingresados sean válidos."

    if precio_diario <= 0:
        return False, "El precio diario debe ser mayor que cero."

    if stock_total < 0:
        return False, "El stock no puede ser negativo."

    if categoria_id <= 0 or tipo_equipo_id <= 0:
        return False, "Seleccione una categoría y un tipo válidos."

    try:
        with Session.begin() as sesion:

            equipo = sesion.get(Equipo, id_equipo)
            categoria = sesion.get(Categoria, categoria_id)
            tipo_equipo = sesion.get(TipoEquipo, tipo_equipo_id)

            if equipo is None:
                return False, "El equipo no existe."

            if categoria is None:
                return False, "La categoría no existe."

            if tipo_equipo is None:
                return False, "El tipo de equipo no existe."

            stock_arrendado = (
                equipo.stock_total - equipo.stock_disponible
            )

            if stock_total < stock_arrendado:
                return False, (
                    "El nuevo stock no puede ser menor "
                    "a los equipos actualmente arrendados."
                )

            equipo.nombre = nombre
            equipo.categoria_id = categoria_id
            equipo.tipo_equipo_id = tipo_equipo_id
            equipo.precio_diario = precio_diario
            equipo.stock_total = stock_total
            equipo.stock_disponible = stock_total - stock_arrendado

        return True, "Equipo actualizado correctamente."

    except (IntegrityError, SQLAlchemyError):
        return False, "Error al actualizar el equipo en la base de datos."

    except (ValueError, TypeError):
        return False, "No se pudo actualizar el equipo. Verifique los datos."


def eliminar_equipo(id_equipo):

    try:
        with Session.begin() as sesion:

            equipo = sesion.get(Equipo, id_equipo)

            if equipo is None:
                return False, "El equipo no existe."

            if equipo.arriendos:
                return False, (
                    "No se puede eliminar un equipo "
                    "que tenga arriendos asociados."
                )

            sesion.delete(equipo)

        return True, "Equipo eliminado correctamente."

    except (IntegrityError, SQLAlchemyError):
        return False, (
            "No se pudo eliminar el equipo porque tiene registros asociados."
        )
