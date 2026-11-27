from datetime import date, datetime

import bcrypt

from datos.modelos.usuario import Usuario
from datos.repositorio.repositorio_usuarios import (
    guardar_usuario, listar_usuarios, usuario_por_correo, usuario_por_id, usuario_por_rut,
)


GENEROS = {'1': 184, '2': 185, '3': 186}


def buscar_usuario_correo(correo):
    return usuario_por_correo(correo.strip().lower())


def obtener_usuarios():
    return listar_usuarios()


def buscar_usuario_id(id_usuario):
    return usuario_por_id(id_usuario)


def actualizar_usuario(usuario, nombre, apellido, correo):
    existente = buscar_usuario_correo(correo)
    if existente and existente.id_usuario != usuario.id_usuario:
        return False
    usuario.nombre = nombre
    usuario.apellido = apellido
    usuario.correo = correo
    guardar_usuario(usuario)
    return True


def deshabilitar_usuario(usuario):
    usuario.habilitado = False
    guardar_usuario(usuario)


def crear_usuario(str_rut, str_nombre, str_apellido, str_correo,
                  str_fecha_nacimiento, genero, str_contrasenia):
    rut = str_rut.strip().replace('.', '').replace('-', '').upper()
    correo = str_correo.strip().lower()
    if usuario_por_rut(rut) or buscar_usuario_correo(correo):
        raise ValueError('El RUT o correo ya está registrado.')
    return guardar_usuario(Usuario(
        rut=rut, nombre=str_nombre, apellido=str_apellido, correo=correo,
        fecha_nacimiento=datetime.strptime(str_fecha_nacimiento, '%d/%m/%Y').date()
        if str_fecha_nacimiento else None,
        genero=GENEROS[genero], fecha_incorporacion=date.today(),
        password=bcrypt.hashpw(str_contrasenia.encode(), bcrypt.gensalt()).decode(),
    ))


def comprobar_contrasenia(usuario, contrasenia):
    hash_guardado = usuario.password
    if not hash_guardado or len(contrasenia.encode()) > 72:
        return False
    if isinstance(hash_guardado, str):
        hash_guardado = hash_guardado.encode()
    try:
        return bcrypt.checkpw(contrasenia.encode(), hash_guardado)
    except ValueError:
        return False
