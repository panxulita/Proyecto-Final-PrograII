
from conexion import Session
from modelos import TipoEquipo
from sqlalchemy.exc import IntegrityError, SQLAlchemyError


def registrar_tipo_equipo(nombre):

    if not isinstance(nombre, str):
        return False, "El nombre del tipo no es válido."

    nombre = nombre.strip()

    if not nombre:
        return False, "Debe ingresar el nombre del tipo de equipo."

    try:
        with Session.begin() as sesion:

            existente = sesion.query(TipoEquipo).filter(
                TipoEquipo.nombre.ilike(nombre)
            ).first()

            if existente:
                return False, "Este tipo de equipo ya existe."

            nuevo_tipo = TipoEquipo(nombre=nombre)

            sesion.add(nuevo_tipo)

        return True, "Tipo de equipo registrado correctamente."

    except (IntegrityError, SQLAlchemyError):
        return False, "No se pudo registrar el tipo de equipo."


def listar_tipos_equipo():

    with Session() as sesion:

        tipos = (
            sesion.query(TipoEquipo)
            .order_by(TipoEquipo.id)
            .all()
        )

        return tipos


def buscar_tipo_equipo(id_tipo):

    with Session() as sesion:
        return sesion.get(TipoEquipo, id_tipo)


def actualizar_tipo_equipo(id_tipo, nombre):

    if not isinstance(nombre, str):
        return False, "El nombre del tipo no es válido."

    nombre = nombre.strip()

    if not nombre:
        return False, "Debe ingresar el nombre del tipo de equipo."

    try:
        with Session.begin() as sesion:

            tipo = sesion.get(TipoEquipo, id_tipo)

            if tipo is None:
                return False, "El tipo de equipo no existe."

            repetido = sesion.query(TipoEquipo).filter(
                TipoEquipo.nombre.ilike(nombre),
                TipoEquipo.id != id_tipo
            ).first()

            if repetido:
                return False, "Ya existe otro tipo con ese nombre."

            tipo.nombre = nombre

        return True, "Tipo de equipo actualizado correctamente."

    except (IntegrityError, SQLAlchemyError):
        return False, "No se pudo actualizar el tipo de equipo."


def eliminar_tipo_equipo(id_tipo):

    try:
        with Session.begin() as sesion:

            tipo = sesion.get(TipoEquipo, id_tipo)

            if tipo is None:
                return False, "El tipo de equipo no existe."

            if tipo.equipos:
                return False, (
                    "No se puede eliminar un tipo de equipo "
                    "que tiene equipos asociados."
                )

            sesion.delete(tipo)

        return True, "Tipo de equipo eliminado correctamente."

    except (IntegrityError, SQLAlchemyError):
        return False, (
            "No se pudo eliminar el tipo de equipo "
            "porque tiene registros asociados."
        )
