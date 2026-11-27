from peewee import AutoField, BooleanField, CharField, DateField, ForeignKeyField, IntegerField

from datos.model_base import ModelBase
from datos.modelos.pais import Pais


class Usuario(ModelBase):
    id_usuario = AutoField()
    rut = CharField(max_length=12, null=True, unique=True)
    nombre = CharField(max_length=25)
    apellido = CharField(max_length=25)
    correo = CharField(max_length=255, unique=True)
    pais = ForeignKeyField(Pais, column_name='pais', null=True, backref='usuarios')
    fecha_nacimiento = DateField(null=True)
    genero = IntegerField()
    fecha_incorporacion = DateField()
    habilitado = BooleanField(default=True)
    password = CharField(max_length=60, null=True)

    class Meta:
        table_name = 'usuarios'
