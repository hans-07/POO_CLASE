from datos.modelos.categoria import Categoria
from datos.modelos.producto import Producto
from datos.modelos.proveedor import Proveedor


def guardar_producto(producto: Producto):
    producto.save(only=producto.dirty_fields if producto.id_producto else None)
    return producto


def listar_productos():
    return list(Producto.select(Producto, Categoria, Proveedor).join(Categoria)
                .switch(Producto).join(Proveedor).order_by(Producto.id_producto))


def producto_por_id(id_producto):
    return Producto.get_or_none(Producto.id_producto == id_producto)


def actualizar_producto(id_producto, nombre=None, descripcion=None, precio_venta=None,
                       categoria=None, proveedor_principal=None):
    producto = producto_por_id(id_producto)
    if producto is None:
        return None

    if nombre is not None:
        producto.nombre = nombre
    if descripcion is not None:
        producto.descripcion = descripcion or None
    if precio_venta is not None:
        producto.precio_venta = precio_venta
    if categoria is not None:
        producto.categoria = categoria
    if proveedor_principal is not None:
        producto.proveedor_principal = proveedor_principal

    return guardar_producto(producto)


def eliminar_producto(id_producto):
    producto = producto_por_id(id_producto)
    if producto is None:
        return False

    return producto.delete_instance() > 0
