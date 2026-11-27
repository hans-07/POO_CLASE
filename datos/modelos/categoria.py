from peewee import AutoField, CharField, TextField

from datos.model_base import ModelBase


class Categoria(ModelBase):
    id_categoria = AutoField()
    nombre_categoria = CharField(max_length=100)
    descripcion = TextField(null=True)

    class Meta:
        table_name = 'categorias'
