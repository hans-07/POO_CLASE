from peewee import Model

from datos.conexion import base_datos

database = base_datos()


class ModelBase(Model):
    class Meta:
        database = database
