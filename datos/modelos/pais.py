from peewee import AutoField, BooleanField, CharField

from datos.model_base import ModelBase


class Pais(ModelBase):
    id_pais = AutoField()
    nombre = CharField(max_length=50, column_name='pais')
    nacionalidad = CharField(max_length=50, null=True)
    iso_2 = CharField(max_length=2, column_name='iso2')
    iso_3 = CharField(max_length=3, column_name='iso3')
    habilitado = BooleanField(default=True)

    class Meta:
        table_name = 'paises'
