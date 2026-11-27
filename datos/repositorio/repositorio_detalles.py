from datos.modelos.detalle_movimiento import DetalleMovimiento
from datos.repositorio.repositorio_inventario import guardar_registro


def listar(documento):
    return documento.detalles.order_by(DetalleMovimiento.id_movimiento)


def guardar(documento, campo_documento, ubicacion, cantidad, costo):
    return guardar_registro(DetalleMovimiento(
        **{campo_documento: documento}, ubicacion=ubicacion, cantidad=cantidad,
        costo_unitario=costo, tipo_movimiento=campo_documento,
    ))


def eliminar(documento, campo_documento):
    campo = getattr(DetalleMovimiento, campo_documento)
    DetalleMovimiento.delete().where(campo == documento).execute()
