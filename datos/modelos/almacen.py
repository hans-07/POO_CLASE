from peewee import AutoField, BooleanField, CharField

from datos.model_base import ModelBase


class Almacen(ModelBase):
    id_almacen = AutoField()
    nombre_almacen = CharField()
    direccion = CharField()
    estado = BooleanField(default=True)

    class Meta:
        table_name = 'almacenes'
