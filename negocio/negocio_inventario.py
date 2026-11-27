from collections import defaultdict
from decimal import Decimal, InvalidOperation

from peewee import MySQLDatabase

from datos.modelos.categoria import Categoria
from datos.modelos.entrada import Entrada
from datos.modelos.salida import Salida
from datos.modelos.ubicacion_almacen import UbicacionAlmacen
from datos.repositorio import (
    repositorio_categorias, repositorio_detalles, repositorio_entradas,
    repositorio_proveedores_alternativos, repositorio_salidas, repositorio_ubicaciones,
)
from datos.repositorio.repositorio_inventario import (
    ajustar_stock, obtener_registro,
)

REPOSITORIOS = {
    Categoria: repositorio_categorias,
    Entrada: repositorio_entradas,
    Salida: repositorio_salidas,
    UbicacionAlmacen: repositorio_ubicaciones,
}


def obtener_relacion(modelo, identificador):
    identificador = int(identificador)
    repositorio = REPOSITORIOS.get(modelo)
    registro = repositorio.buscar(identificador) if repositorio else obtener_registro(modelo, identificador)
    if registro is None:
        raise ValueError(f'No existe {modelo.__name__} con ID {identificador}.')
    return registro


def listar_inventario(modelo):
    return REPOSITORIOS[modelo].listar()


def listar_detalles(documento):
    return repositorio_detalles.listar(documento)


def guardar_inventario(registro, datos):
    for campo, valor in datos.items():
        setattr(registro, campo, valor)
    return REPOSITORIOS[type(registro)].guardar(registro)


def eliminar_inventario(registro):
    return REPOSITORIOS[type(registro)].eliminar(registro)


def listar_proveedores_alternativos(producto):
    return repositorio_proveedores_alternativos.listar(producto)


def asociar_proveedor_alternativo(producto, proveedor):
    if proveedor == producto.proveedor_principal:
        return False
    repositorio_proveedores_alternativos.guardar(producto, proveedor)
    return True


def quitar_proveedor_alternativo(producto, proveedor):
    return repositorio_proveedores_alternativos.eliminar(producto, proveedor)


def decimal_positivo(valor, maximo=Decimal('99999999.99')):
    try:
        numero = Decimal(valor)
    except (InvalidOperation, TypeError):
        raise ValueError('Ingrese un importe válido.') from None
    if not numero.is_finite() or not 0 <= numero <= maximo or numero != round(numero, 2):
        raise ValueError('El importe debe ser no negativo y tener hasta dos decimales.')
    return numero


def preparar_detalle(id_ubicacion, cantidad, costo):
    cantidad = int(cantidad)
    if not 0 < cantidad <= 2147483647:
        raise ValueError('Ingrese una cantidad positiva dentro del rango de inventario.')
    return obtener_relacion(UbicacionAlmacen, id_ubicacion), cantidad, decimal_positivo(costo)


def _bloquear_documento(modelo, identificador):
    consulta = modelo.select().where(modelo._meta.primary_key == identificador)
    if isinstance(modelo._meta.database, MySQLDatabase):
        consulta = consulta.for_update()
    documento = consulta.first()
    if documento is None:
        raise ValueError('Documento inexistente.')
    return documento


def _aplicar_detalles(documento, nuevos):
    signo = 1 if isinstance(documento, Entrada) else -1
    diferencias = defaultdict(int)
    for detalle in listar_detalles(documento):
        diferencias[detalle.ubicacion_id] -= signo * detalle.cantidad
    for ubicacion, cantidad, _ in nuevos:
        diferencias[ubicacion.id_ubicacion] += signo * cantidad
    for id_ubicacion, diferencia in sorted(diferencias.items()):
        if diferencia and not ajustar_stock(id_ubicacion, diferencia):
            raise ValueError(f'El saldo resultante está fuera de rango en la ubicación {id_ubicacion}.')
    campo_documento = 'entrada' if signo == 1 else 'salida'
    repositorio_detalles.eliminar(documento, campo_documento)
    for ubicacion, cantidad, costo in nuevos:
        repositorio_detalles.guardar(documento, campo_documento, ubicacion, cantidad, costo)


def guardar_documento(modelo, identificador, datos, detalles):
    with modelo._meta.database.atomic():
        documento = _bloquear_documento(modelo, identificador) if identificador else modelo()
        if detalles is not None:
            if not detalles:
                raise ValueError('Ingrese al menos un detalle.')
            total = sum(cantidad * costo for _, cantidad, costo in detalles)
            total = decimal_positivo(total, Decimal('9999999999.99'))
            campo_total = 'costo_total' if modelo is Entrada else 'monto_total'
            setattr(documento, campo_total, total)
        elif identificador is None:
            raise ValueError('Ingrese al menos un detalle.')
        guardar_inventario(documento, datos)
        if detalles is not None:
            _aplicar_detalles(documento, detalles)
        return documento


def eliminar_documento(modelo, identificador):
    with modelo._meta.database.atomic():
        documento = _bloquear_documento(modelo, identificador)
        _aplicar_detalles(documento, [])
        eliminar_inventario(documento)
