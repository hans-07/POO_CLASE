# Sistema de Gestión de Inventario

Aplicación de consola en Python con MySQL y Peewee. Sigue la estructura de
`IEC_N2_C2_POO`.

## Integrantes

- Hans Parra
- Salomon Obando

## Estructura

- `presentacion/` contiene el inicio de sesión y los menús.
- `negocio/` contiene las reglas de usuarios e inventario.
- `datos/modelos/` contiene una clase ORM por entidad y `datos/repositorio/`
  contiene las consultas y operaciones de persistencia.
- `datos/model_base.py` define `ModelBase`, la clase que comparten los modelos.
- `datos/sql/` contiene el esquema y su migración.
- `DiagramaDeClase.drawio.png` describe el modelo de inventario.

## Instalación

Desde `POO_CLASE`, con Python 3.10 o superior y MySQL disponibles:

```powershell
python -m pip install -r requirements.txt
```

La aplicación usa Peewee y PyMySQL para la persistencia, python-decouple para la
configuración, Maskpass y BCrypt para las contraseñas, y PrettyTable para las
tablas en la consola. Las versiones están en `requirements.txt`.

### Configuración de MySQL

En la consola de MySQL o en la pestaña **SQL** de phpMyAdmin, ejecuta estos
comandos con una cuenta administradora:

```sql
CREATE DATABASE IF NOT EXISTS pyme_db CHARACTER SET utf8mb4;
CREATE USER IF NOT EXISTS 'pyme_user'@'localhost' IDENTIFIED BY 'Pyme_2026!Secure';
GRANT ALL PRIVILEGES ON pyme_db.* TO 'pyme_user'@'localhost';
```

Si `pyme_user` ya existe y quieres asignarle la contraseña del ejemplo, ejecuta:

```sql
ALTER USER 'pyme_user'@'localhost' IDENTIFIED BY 'Pyme_2026!Secure';
```

Crea o actualiza el archivo `.env` en la raíz de `POO_CLASE` con estos valores:

```dotenv
db=pyme_db
host=localhost
port=3306
user=pyme_user
password=Pyme_2026!Secure
```

En una base nueva, ejecuta estos scripts en orden:

1. `datos/sql/2026.09.11_9.40_ddl_pyme.sql`
2. `datos/sql/2026.11.26_ddl_relaciones_login.sql`

En una base con el esquema anterior, respalda los datos y ejecuta solo el
segundo script con la aplicación detenida y configura el cliente SQL para detenerse ante el primer error. Antes de ejecutarlo, revisa que
cada detalle anterior pertenezca a un solo documento como máximo, que los
correos y RUT normalizados sean únicos y que los países asignados existan.
Si una instalación interrumpida dejó pendiente la creación de `usuarios`,
ejecuta primero el bloque `CREATE TABLE usuarios` del primer script.
El saldo de stock existente se conserva durante la actualización. Para editar
o eliminar un documento histórico, su movimiento debe estar reflejado en
ese saldo.

## Uso

```powershell
python main.py
```

Para crear la primera cuenta, escribe tu correo en el login y responde `s`
cuando la aplicación ofrezca registrarte. Luego inicia sesión con esa cuenta.
La contraseña se introduce de forma enmascarada y se guarda con BCrypt.
En **Gestión de usuarios** puedes consultar, crear, editar y deshabilitar cuentas.
Los usuarios deshabilitados quedan fuera del sistema.

El menú permite gestionar productos, proveedores, almacenes, categorías,
ubicaciones de stock y proveedores alternativos. Cada entrada o salida admite
varios detalles. Al crear, reemplazar o borrar detalles, el sistema actualiza
el stock y el documento en la misma transacción. Una operación que dejaría
stock negativo se rechaza.

En **Gestión de almacenes → Ubicaciones de almacén → Listar** se muestran las
cantidades disponibles por producto y ubicación. La etiqueta **BAJO MÍNIMO**
identifica los casos en los que el stock actual es inferior al mínimo indicado.
