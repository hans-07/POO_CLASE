from datos.modelos.usuario import Usuario


def guardar_usuario(usuario: Usuario):
    usuario.save(only=usuario.dirty_fields if usuario.id_usuario else None)
    return usuario


def usuario_por_rut(rut):
    return Usuario.get_or_none(Usuario.rut == rut)


def usuario_por_correo(correo):
    return Usuario.get_or_none(Usuario.correo == correo)


def listar_usuarios():
    return Usuario.select().order_by(Usuario.id_usuario)


def usuario_por_id(id_usuario):
    return Usuario.get_or_none(Usuario.id_usuario == id_usuario)
