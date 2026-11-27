from auxiliares.auxiliar import nombre_app, version_app
from presentacion.menu_almacenes import menu_almacenes
from presentacion.menu_productos import menu_productos
from presentacion.menu_proveedores import menu_proveedores
from presentacion.presentacion_usuarios import menu_usuarios


def menu_principal(id_sesion):
    titulo = f'{nombre_app} {version_app}'
    print(f'\n{titulo}')
    print('=' * len(titulo))

    while True:
        print('[1] - Gestión de productos')
        print('[2] - Gestión de almacenes')
        print('[3] - Gestión de proveedores')
        print('[4] - Cerrar sesión')
        print('[5] - Gestión de usuarios')

        match input('Ingrese una opción [1-5]: ').strip():
            case '1':
                menu_productos()
            case '2':
                menu_almacenes()
            case '3':
                menu_proveedores()
            case '4':
                print('Cerrar Sesión')
                return
            case '5':
                menu_usuarios(id_sesion)
            case _:
                print('Opción ingresada no corresponde. Ingrese nuevamente.')
