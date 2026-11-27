import maskpass
from prettytable import PrettyTable
from peewee import IntegrityError

from auxiliares.auxiliar import nombre_app, version_app
from auxiliares.validaciones import (
    validar_contrasenia_segura, validar_correo, validar_genero, validar_rut,
)
from negocio.negocio_usuarios import (
    actualizar_usuario, buscar_usuario_correo, buscar_usuario_id, comprobar_contrasenia,
    crear_usuario, deshabilitar_usuario, obtener_usuarios,
)


def solicitar_correo(mensaje='Correo (Enter para salir): ', actual=''):
    while True:
        correo = input(mensaje).strip().lower() or actual
        if not correo or (len(correo) <= 255 and validar_correo(correo)):
            return correo
        print('Correo electrónico inválido.')


def solicitar_nombre(etiqueta, actual=''):
    while True:
        nombre = input(etiqueta).strip() or actual
        if 0 < len(nombre) <= 25:
            return nombre
        print('Ingrese entre 1 y 25 caracteres.')


def datos_usuario(correo):
    try:
        rut = input('RUT: ').strip()
        if not validar_rut(rut):
            raise ValueError('RUT inválido.')
        nombre = solicitar_nombre('Nombre: ').title()
        apellido = solicitar_nombre('Apellido: ').title()
        nacimiento = input('Fecha de nacimiento (dd/mm/aaaa o Enter): ').strip()
        genero = input('Género [1 Masculino, 2 Femenino, 3 Otro]: ').strip()
        if not validar_genero(genero):
            raise ValueError('Género inválido.')
        while True:
            clave = maskpass.askpass(prompt='Contraseña: ', mask='*')
            if validar_contrasenia_segura(clave):
                break
            print('Use 8 a 15 caracteres con mayúscula, minúscula, número y símbolo ($@!%*?&).')
        usuario = crear_usuario(rut, nombre, apellido, correo, nacimiento, genero, clave)
        print(f'Usuario registrado con ID {usuario.id_usuario}.')
    except ValueError as error:
        print(error)
    except IntegrityError:
        print('El RUT o correo ya está registrado.')


def mostrar_usuarios():
    tabla_usuario = PrettyTable()
    tabla_usuario.field_names = [
        'ID',
        'RUT',
        'NOMBRE',
        'APELLIDO',
        'CORREO',
        'ESTADO'
    ]
    for usuario in obtener_usuarios():
        estado = 'Habilitado' if usuario.habilitado else 'Deshabilitado'
        tabla_usuario.add_row([
            usuario.id_usuario,
            usuario.rut or "-",
            usuario.nombre,
            usuario.apellido,
            usuario.correo,
            estado
        ])
    print(tabla_usuario)


def seleccionar_usuario():
    try:
        identificador = int(input('ID del usuario: '))
    except ValueError:
        print('Ingrese un ID numérico.')
        return None
    usuario = buscar_usuario_id(identificador)
    if usuario is None:
        print('Usuario no encontrado.')
    return usuario


def editar_usuario():
    usuario = seleccionar_usuario()
    if usuario is None:
        return
    nombre = solicitar_nombre(f'Nombre [{usuario.nombre}]: ', usuario.nombre)
    apellido = solicitar_nombre(f'Apellido [{usuario.apellido}]: ', usuario.apellido)
    correo = solicitar_correo(f'Correo [{usuario.correo}]: ', usuario.correo)
    try:
        actualizado = actualizar_usuario(usuario, nombre, apellido, correo)
    except IntegrityError:
        actualizado = False
    print('Usuario actualizado.' if actualizado else 'El correo ya está registrado.')


def confirmar_deshabilitacion(id_sesion):
    usuario = seleccionar_usuario()
    if usuario is None:
        return
    if usuario.id_usuario == id_sesion:
        print('No puedes deshabilitar la cuenta de tu sesión.')
    elif not usuario.habilitado:
        print('El usuario ya está deshabilitado.')
    elif input(f'¿Deshabilitar a {usuario.correo}? (s/n): ').strip().lower() == 's':
        deshabilitar_usuario(usuario)
        print('Usuario deshabilitado.')


def menu_usuarios(id_sesion):
    while True:
        print('\nGestión de usuarios')
        print('[1] - Consultar usuarios\n[2] - Crear usuario\n[3] - Editar usuario')
        print('[4] - Deshabilitar usuario\n[0] - Volver')
        match input('Ingrese una opción [0-4]: ').strip():
            case '1':
                mostrar_usuarios()
            case '2':
                correo = solicitar_correo('Correo (Enter para cancelar): ')
                if correo:
                    datos_usuario(correo)
            case '3':
                editar_usuario()
            case '4':
                confirmar_deshabilitacion(id_sesion)
            case '0':
                return
            case _:
                print('Opción inválida.')


def login_usuario():
    from presentacion.menu import menu_principal

    while True:
        titulo = f'{nombre_app} {version_app}'
        print(f'\n{titulo}')
        print('=' * len(titulo))
        print('\nIngrese los datos de\nInicio de Sesión')
        correo = solicitar_correo()
        if not correo:
            return
        usuario = buscar_usuario_correo(correo)
        if usuario is None:
            if input('Usuario no registrado. ¿Desea registrarse? (s/n): ').strip().lower() == 's':
                datos_usuario(correo)
        elif not usuario.habilitado:
            print('Usuario deshabilitado.')
        elif not usuario.password:
            print('El usuario no tiene una contraseña configurada.')
        else:
            for _ in range(2):
                clave = maskpass.askpass(prompt='Contraseña: ', mask='*')
                if comprobar_contrasenia(usuario, clave):
                    print('¡Contraseña correcta!')
                    menu_principal(usuario.id_usuario)
                    break
                print('Contraseña incorrecta.')
            else:
                print('Se agotaron los intentos de este inicio de sesión.')
                return
