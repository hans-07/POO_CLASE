from datos.modelos.salida import Salida
from datos.repositorio.repositorio_inventario import (
    eliminar_registro, guardar_registro, listar_registros, obtener_registro,
)


def guardar(registro: Salida):
    return guardar_registro(registro)


def listar():
    return listar_registros(Salida)


def buscar(identificador):
    return obtener_registro(Salida, identificador)


def eliminar(registro: Salida):
    return eliminar_registro(registro)
