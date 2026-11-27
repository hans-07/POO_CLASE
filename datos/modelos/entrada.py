from datetime import datetime

from peewee import AutoField, CharField, DateTimeField, DecimalField, TextField

from datos.model_base import ModelBase


class Entrada(ModelBase):
    id_entrada = AutoField()
    fecha_hora = DateTimeField(default=datetime.now)
    numero_factura = CharField(max_length=50)
    costo_total = DecimalField(decimal_places=2, max_digits=12, default=0.00)
    observacion = TextField(null=True)

    class Meta:
        table_name = 'entradas'
