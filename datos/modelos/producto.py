from peewee import AutoField, CharField, DecimalField, ForeignKeyField, TextField

from datos.model_base import ModelBase
from datos.modelos.categoria import Categoria
from datos.modelos.proveedor import Proveedor


class Producto(ModelBase):
    id_producto = AutoField()
    nombre = CharField()
    descripcion = TextField(null=True)
    precio_venta = DecimalField(decimal_places=2, max_digits=10, default=0)
    categoria = ForeignKeyField(Categoria, column_name='categoria', backref='productos')
    proveedor_principal = ForeignKeyField(
        Proveedor, column_name='proveedor_principal', backref='productos_principales'
    )

    class Meta:
        table_name = 'productos'

    def verificar_stock_critico(self):
        return self.ubicaciones.where(
            self.ubicaciones.model.stock_actual <= self.ubicaciones.model.stock_minimo
        ).exists()

    def obtener_datos_comerciales(self):
        return f'{self.nombre} | ${self.precio_venta:.2f} | {self.proveedor_principal.razon_social}'
