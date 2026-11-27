from datos.modelos.ubicacion_almacen import UbicacionAlmacen


def listar_registros(modelo):
    return modelo.select().order_by(modelo._meta.primary_key)


def obtener_registro(modelo, identificador):
    return modelo.get_or_none(modelo._meta.primary_key == identificador)


def guardar_registro(registro):
    registro.save(only=registro.dirty_fields if registro.get_id() else None)
    return registro


def eliminar_registro(registro):
    return registro.delete_instance()


def ajustar_stock(id_ubicacion, diferencia):
    ubicacion = UbicacionAlmacen
    saldo = ubicacion.stock_actual + diferencia
    return (ubicacion.update(stock_actual=saldo)
            .where(ubicacion.id_ubicacion == id_ubicacion,
                   saldo.between(0, 2147483647))
            .execute())
