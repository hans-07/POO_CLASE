from datetime import datetime

from peewee import AutoField, CharField, DateTimeField, DecimalField

from datos.model_base import ModelBase


class Salida(ModelBase):
    id_salida = AutoField()
    fecha_hora = DateTimeField(default=datetime.now)
    motivo = CharField()
    monto_total = DecimalField(decimal_places=2, max_digits=12, default=0.00)
    estado_salida = CharField(max_length=20, default='pendiente')

    class Meta:
        table_name = 'salidas'
