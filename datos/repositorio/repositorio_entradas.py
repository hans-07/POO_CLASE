from datos.modelos.entrada import Entrada
from datos.repositorio.repositorio_inventario import (
    eliminar_registro, guardar_registro, listar_registros, obtener_registro,
)


def guardar(registro: Entrada):
    return guardar_registro(registro)


def listar():
    return listar_registros(Entrada)


def buscar(identificador):
    return obtener_registro(Entrada, identificador)


def eliminar(registro: Entrada):
    return eliminar_registro(registro)
