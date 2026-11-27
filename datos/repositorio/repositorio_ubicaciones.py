from datos.modelos.ubicacion_almacen import UbicacionAlmacen
from datos.repositorio.repositorio_inventario import (
    eliminar_registro, guardar_registro, listar_registros, obtener_registro,
)


def guardar(registro: UbicacionAlmacen):
    return guardar_registro(registro)


def listar():
    return listar_registros(UbicacionAlmacen)


def buscar(identificador):
    return obtener_registro(UbicacionAlmacen, identificador)


def eliminar(registro: UbicacionAlmacen):
    return eliminar_registro(registro)
