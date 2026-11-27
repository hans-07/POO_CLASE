from datetime import datetime

from peewee import AutoField, CharField, DateTimeField, DecimalField, ForeignKeyField, IntegerField

from datos.model_base import ModelBase
from datos.modelos.entrada import Entrada
from datos.modelos.salida import Salida
from datos.modelos.ubicacion_almacen import UbicacionAlmacen


class DetalleMovimiento(ModelBase):
    id_movimiento = AutoField()
    ubicacion = ForeignKeyField(UbicacionAlmacen, column_name='id_ubicacion', object_id_name='ubicacion_id', backref='movimientos')
    entrada = ForeignKeyField(Entrada, column_name='id_entrada', object_id_name='entrada_id', null=True, backref='detalles')
    salida = ForeignKeyField(Salida, column_name='id_salida', object_id_name='salida_id', null=True, backref='detalles')
    fecha_hora = DateTimeField(default=datetime.now)
    tipo_movimiento = CharField(max_length=20)
    motivo = CharField(null=True)
    cantidad = IntegerField()
    costo_unitario = DecimalField(decimal_places=2, max_digits=10, default=0)

    class Meta:
        table_name = 'detalle_movimientos'

    def calcular_subtotal(self):
        return self.cantidad * self.costo_unitario
