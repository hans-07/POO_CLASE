from datos.modelos.categoria import Categoria
from datos.repositorio.repositorio_inventario import (
    eliminar_registro, guardar_registro, listar_registros, obtener_registro,
)


def guardar(registro: Categoria):
    return guardar_registro(registro)


def listar():
    return listar_registros(Categoria)


def buscar(identificador):
    return obtener_registro(Categoria, identificador)


def eliminar(registro: Categoria):
    return eliminar_registro(registro)
