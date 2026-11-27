from peewee import AutoField, ForeignKeyField, IntegerField

from datos.model_base import ModelBase
from datos.modelos.almacen import Almacen
from datos.modelos.producto import Producto


class UbicacionAlmacen(ModelBase):
    id_ubicacion = AutoField()
    almacen = ForeignKeyField(Almacen, column_name='id_almacen', object_id_name='almacen_id', backref='ubicaciones')
    producto = ForeignKeyField(Producto, column_name='id_producto', object_id_name='producto_id', backref='ubicaciones')
    stock_actual = IntegerField(default=0)
    stock_minimo = IntegerField(default=0)

    class Meta:
        table_name = 'ubicacion_almacenes'

    def consultar_capacidad_disponible(self):
        return max(self.stock_actual - self.stock_minimo, 0)
