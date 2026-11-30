
from conexion import Session
from modelos import Arriendo, Equipo, Cliente
from datetime import date
from sqlalchemy.orm import joinedload
from sqlalchemy.exc import SQLAlchemyError


def registrar_arriendo(equipo_id, cliente_id, fecha_inicio,
                       fecha_fin_prevista, cantidad):

    # Validar identificadores
    if not isinstance(equipo_id, int) or equipo_id <= 0:
        return False, "El equipo seleccionado no es válido."

    if not isinstance(cliente_id, int) or cliente_id <= 0:
        return False, "El cliente seleccionado no es válido."

    # Validar cantidad
    if isinstance(cantidad, bool) or not isinstance(cantidad, int):
        return False, "La cantidad debe ser un número entero."

    if cantidad <= 0:
        return False, "La cantidad debe ser mayor a cero."

    # Validar fechas
    if not isinstance(fecha_inicio, date) or not isinstance(fecha_fin_prevista, date):
        return False, "Las fechas ingresadas no son válidas."

    if fecha_fin_prevista < fecha_inicio:
        return False, "La fecha de término no puede ser anterior al inicio."

    if fecha_inicio < date.today():
        return False, "La fecha de inicio no puede ser anterior a hoy."

    try:
        with Session.begin() as sesion:

            equipo = sesion.get(Equipo, equipo_id)
            cliente = sesion.get(Cliente, cliente_id)

            if equipo is None:
                return False, "El equipo no existe."

            if cliente is None:
                return False, "El cliente no existe."

            if equipo.stock_disponible < 0:
                return False, "El stock disponible presenta un valor inválido."

            if cantidad > equipo.stock_disponible:
                return False, (
                    f"Stock insuficiente. "
                    f"Disponibles: {equipo.stock_disponible} unidades."
                )

            equipo.stock_disponible -= cantidad

            nuevo_arriendo = Arriendo(
                equipo_id=equipo_id,
                cliente_id=cliente_id,
                fecha_inicio=fecha_inicio,
                fecha_fin_prevista=fecha_fin_prevista,
                cantidad=cantidad,
                estado="ACTIVO"
            )

            sesion.add(nuevo_arriendo)

        return True, "Arriendo registrado correctamente."

    except SQLAlchemyError:
        return False, "Error al registrar el arriendo en la base de datos."


def listar_arriendos_activos():

    with Session() as sesion:

        arriendos = (
            sesion.query(Arriendo)
            .options(
                joinedload(Arriendo.equipo).joinedload(Equipo.categoria),
                joinedload(Arriendo.cliente)
            )
            .filter(Arriendo.estado == "ACTIVO")
            .order_by(Arriendo.id)
            .all()
        )

        return arriendos


def listar_historial_arriendos():

    with Session() as sesion:

        arriendos = (
            sesion.query(Arriendo)
            .options(
                joinedload(Arriendo.equipo).joinedload(Equipo.categoria),
                joinedload(Arriendo.cliente)
            )
            .order_by(Arriendo.id)
            .all()
        )

        return arriendos


def registrar_devolucion(id_arriendo):

    if not isinstance(id_arriendo, int) or id_arriendo <= 0:
        return False, "El identificador del arriendo no es válido."

    try:
        with Session.begin() as sesion:

            arriendo = sesion.get(Arriendo, id_arriendo)

            if arriendo is None:
                return False, "El arriendo no existe."

            if arriendo.estado != "ACTIVO":
                return False, "Este arriendo ya fue devuelto."

            equipo = sesion.get(Equipo, arriendo.equipo_id)

            if equipo is None:
                return False, "No se encontró el equipo asociado."

            nuevo_stock = equipo.stock_disponible + arriendo.cantidad

            if nuevo_stock > equipo.stock_total:
                return False, (
                    "La devolución supera el stock total permitido. "
                    "Revise el inventario."
                )

            equipo.stock_disponible = nuevo_stock
            arriendo.estado = "DEVUELTO"

        return True, "Devolución registrada y stock restituido correctamente."

    except SQLAlchemyError:
        return False, "Error al registrar la devolución en la base de datos."


def eliminar_arriendo(id_arriendo):

    if not isinstance(id_arriendo, int) or id_arriendo <= 0:
        return False, "El identificador del arriendo no es válido."

    try:
        with Session.begin() as sesion:

            arriendo = sesion.get(Arriendo, id_arriendo)

            if arriendo is None:
                return False, "El arriendo no existe."

            if arriendo.estado == "ACTIVO":

                equipo = sesion.get(Equipo, arriendo.equipo_id)

                if equipo is None:
                    return False, "No se encontró el equipo asociado."

                nuevo_stock = equipo.stock_disponible + arriendo.cantidad

                if nuevo_stock > equipo.stock_total:
                    return False, "La eliminación produciría un stock inválido."

                equipo.stock_disponible = nuevo_stock

            sesion.delete(arriendo)

        return True, "Arriendo eliminado correctamente."

    except SQLAlchemyError:
        return False, "Error al eliminar el arriendo de la base de datos."


def eliminar_todos_los_arriendos():

    try:
        with Session.begin() as sesion:

            arriendos = sesion.query(Arriendo).all()

            # Calcular las unidades que deben restituirse por equipo.
            restituciones = {}

            for arriendo in arriendos:

                if arriendo.estado == "ACTIVO":
                    restituciones[arriendo.equipo_id] = (
                        restituciones.get(arriendo.equipo_id, 0)
                        + arriendo.cantidad
                    )

            # Validar todos los equipos antes de modificar el inventario.
            equipos = {}

            for equipo_id, cantidad in restituciones.items():

                equipo = sesion.get(Equipo, equipo_id)

                if equipo is None:
                    return False, "No se encontró un equipo asociado a un arriendo activo."

                nuevo_stock = equipo.stock_disponible + cantidad

                if nuevo_stock > equipo.stock_total:
                    return False, "La eliminación produciría un stock inválido."

                equipos[equipo_id] = (equipo, nuevo_stock)

            # Restituir el stock.
            for equipo, nuevo_stock in equipos.values():
                equipo.stock_disponible = nuevo_stock

            cantidad_eliminados = len(arriendos)

            sesion.query(Arriendo).delete(
                synchronize_session=False
            )

        return True, f"Se eliminaron {cantidad_eliminados} arriendos correctamente."

    except SQLAlchemyError:
        return False, "Error al eliminar los arriendos de la base de datos."
