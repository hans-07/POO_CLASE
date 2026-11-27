from peewee import IntegrityError

from datos.modelos.almacen import Almacen
from datos.modelos.categoria import Categoria
from datos.modelos.entrada import Entrada
from datos.modelos.producto import Producto
from datos.modelos.proveedor import Proveedor
from datos.modelos.salida import Salida
from datos.modelos.ubicacion_almacen import UbicacionAlmacen
from negocio.negocio_inventario import (
    asociar_proveedor_alternativo, eliminar_documento, eliminar_inventario, guardar_documento,
    guardar_inventario, listar_detalles, listar_inventario, listar_proveedores_alternativos, obtener_relacion,
    preparar_detalle, quitar_proveedor_alternativo,
)


def solicitar_texto(etiqueta, anterior=None, limite=255):
    valor = input(f'{etiqueta}: ').strip() or anterior
    if not valor or len(valor) > limite:
        raise ValueError(f'{etiqueta} es obligatorio y admite hasta {limite} caracteres.')
    return valor


def _menu_crud(titulo, listar, crear, editar, eliminar):
    while True:
        print(f'\n{titulo}\n[1] Listar\n[2] Crear\n[3] Editar\n[4] Eliminar\n[0] Volver')
        opcion = input('Opción: ').strip()
        try:
            if opcion == '1':
                listar()
            elif opcion == '2':
                crear()
                print('Registro creado.')
            elif opcion == '3':
                editar()
                print('Registro actualizado.')
            elif opcion == '4':
                if input('¿Confirma la eliminación? (s/n): ').strip().lower() == 's':
                    eliminar()
                    print('Registro eliminado.')
            elif opcion == '0':
                return
            else:
                print('Opción inválida.')
        except ValueError as error:
            print(error)
        except IntegrityError:
            print('Operación rechazada. Revise registros duplicados o asociados.')


def _menu_catalogo(titulo, modelo, formato, capturar):
    def listar():
        for registro in listar_inventario(modelo):
            print(f'{registro.get_id()} | {formato(registro)}')

    def guardar(registro):
        guardar_inventario(registro, capturar(registro))

    def seleccionar():
        return obtener_relacion(modelo, input('ID: '))

    _menu_crud(titulo, listar, lambda: guardar(modelo()), lambda: guardar(seleccionar()),
               lambda: eliminar_inventario(seleccionar()))


def menu_categorias():
    def capturar(categoria):
        return {
            'nombre_categoria': solicitar_texto('Nombre (Enter para conservar)',
                                                 categoria.nombre_categoria, 100),
            'descripcion': input('Descripción (Enter para conservar, - para borrar): ').strip(),
        }

    def datos(categoria):
        valores = capturar(categoria)
        descripcion = valores['descripcion']
        valores['descripcion'] = None if descripcion == '-' else descripcion or categoria.descripcion
        return valores

    _menu_catalogo('Categorías', Categoria, lambda c: f'{c.nombre_categoria} | {c.descripcion or "-"}', datos)


def mostrar_stock(ubicacion):
    estado = ' | BAJO MÍNIMO' if ubicacion.stock_actual < ubicacion.stock_minimo else ''
    return (f'{ubicacion.almacen.nombre_almacen} | {ubicacion.producto.nombre} | '
            f'Stock {ubicacion.stock_actual} (mínimo {ubicacion.stock_minimo}){estado}')


def menu_ubicaciones():
    def datos(ubicacion):
        minimo = input(f'Stock mínimo [{ubicacion.stock_minimo}]: ').strip()
        minimo = int(minimo) if minimo else ubicacion.stock_minimo
        if not 0 <= minimo <= 2147483647:
            raise ValueError('Stock mínimo fuera de rango.')
        if ubicacion.get_id():
            return {'stock_minimo': minimo}
        return {
            'almacen': obtener_relacion(Almacen, input('ID de almacén: ')),
            'producto': obtener_relacion(Producto, input('ID de producto: ')),
            'stock_minimo': minimo,
        }

    _menu_catalogo('Ubicaciones', UbicacionAlmacen, mostrar_stock, datos)


def menu_alternativos():
    while True:
        print('\nProveedores alternativos\n[1] Listar\n[2] Asociar\n[3] Quitar asociación\n[0] Volver')
        opcion = input('Opción: ').strip()
        if opcion == '0':
            return
        if opcion not in ('1', '2', '3'):
            print('Opción inválida.')
            continue
        try:
            producto = obtener_relacion(Producto, input('ID de producto: '))
            if opcion == '1':
                for enlace in listar_proveedores_alternativos(producto):
                    print(f'{enlace.proveedor_id} | {enlace.proveedor.razon_social}')
            else:
                proveedor = obtener_relacion(Proveedor, input('ID de proveedor: '))
                if opcion == '2':
                    if asociar_proveedor_alternativo(producto, proveedor):
                        print('Proveedor asociado.')
                    else:
                        print('Seleccione un proveedor distinto al principal.')
                else:
                    borrados = quitar_proveedor_alternativo(producto, proveedor)
                    print('Asociación eliminada.' if borrados else 'Asociación inexistente.')
        except ValueError as error:
            print(error)


def _capturar_detalles():
    detalles = []
    while ubicacion := input('ID de ubicación (Enter para terminar): ').strip():
        detalles.append(preparar_detalle(ubicacion, input('Cantidad: '), input('Costo unitario: ')))
    return detalles


def _menu_documentos(titulo, modelo, campo, etiqueta, limite):
    def listar():
        for documento in listar_inventario(modelo):
            print(f'{documento.get_id()} | {documento.fecha_hora} | {getattr(documento, campo)}')
            for detalle in listar_detalles(documento):
                print(f'  Ubicación {detalle.ubicacion_id} | {detalle.cantidad} x '
                      f'{detalle.costo_unitario:.2f} = {detalle.calcular_subtotal():.2f}')

    def guardar(identificador=None):
        anterior = (
            obtener_relacion(modelo, identificador) if identificador is not None else modelo()
        )
        datos = {campo: solicitar_texto(etiqueta, getattr(anterior, campo), limite)}
        if modelo is Entrada:
            observacion = input('Observación (Enter para conservar, - para borrar): ').strip()
            datos['observacion'] = None if observacion == '-' else observacion or anterior.observacion
        else:
            estado = input(f'Estado [{anterior.estado_salida}]: ').strip() or anterior.estado_salida
            if len(estado) > 20:
                raise ValueError('El estado admite hasta 20 caracteres.')
            datos['estado_salida'] = estado
        reemplazar = identificador is None or (
            input('¿Reemplazar todos los detalles? (s/n): ').strip().lower() == 's'
        )
        guardar_documento(modelo, identificador, datos, _capturar_detalles() if reemplazar else None)

    _menu_crud(titulo, listar, guardar, lambda: guardar(int(input('ID: '))),
               lambda: eliminar_documento(modelo, int(input('ID: '))))


def menu_entradas():
    _menu_documentos('Entradas', Entrada, 'numero_factura', 'Número de factura', 50)


def menu_salidas():
    _menu_documentos('Salidas', Salida, 'motivo', 'Motivo', 255)
