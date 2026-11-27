from peewee import CompositeKey, ForeignKeyField

from datos.model_base import ModelBase
from datos.modelos.producto import Producto
from datos.modelos.proveedor import Proveedor


class ProductoProveedor(ModelBase):
    producto = ForeignKeyField(Producto, column_name='id_producto', object_id_name='producto_id', backref='proveedores_alternativos',
                               on_delete='CASCADE')
    proveedor = ForeignKeyField(Proveedor, column_name='id_proveedor', object_id_name='proveedor_id', backref='productos_alternativos',
                                on_delete='CASCADE')

    class Meta:
        table_name = 'producto_proveedores'
        primary_key = CompositeKey('producto', 'proveedor')
