from datos.modelos.producto_proveedor import ProductoProveedor


def listar(producto):
    return producto.proveedores_alternativos


def guardar(producto, proveedor):
    enlace, _ = ProductoProveedor.get_or_create(producto=producto, proveedor=proveedor)
    return enlace


def eliminar(producto, proveedor):
    return (ProductoProveedor.delete()
            .where(ProductoProveedor.producto == producto,
                   ProductoProveedor.proveedor == proveedor)
            .execute())
