USE pyme_db;

-- Ejecutar una sola vez después del DDL original, con la aplicación detenida.
-- Comprobar los usuarios antes de modificar tablas permanentes.
CREATE TEMPORARY TABLE migracion_usuarios (
    rut VARCHAR(12) NULL UNIQUE,
    correo VARCHAR(255) NOT NULL UNIQUE,
    pais_valido INT NOT NULL
);

INSERT INTO migracion_usuarios (rut, correo, pais_valido)
SELECT NULLIF(UPPER(REPLACE(REPLACE(TRIM(usuario.rut), '.', ''), '-', '')), ''),
       LOWER(TRIM(usuario.correo)),
       CASE WHEN usuario.pais IS NULL THEN 0 ELSE pais.id_pais END
FROM usuarios AS usuario
LEFT JOIN paises AS pais ON pais.id_pais = usuario.pais;

DROP TEMPORARY TABLE migracion_usuarios;

CREATE TEMPORARY TABLE migracion_documentos (
    id_movimiento INT NOT NULL PRIMARY KEY,
    id_entrada INT NULL,
    id_salida INT NULL
);

-- La clave primaria detecta detalles compartidos entre documentos antiguos.
INSERT INTO migracion_documentos (id_movimiento, id_entrada)
SELECT id_movimiento, id_entrada FROM entradas;
INSERT INTO migracion_documentos (id_movimiento, id_salida)
SELECT id_movimiento, id_salida FROM salidas;

ALTER TABLE detalle_movimientos
    ADD COLUMN id_entrada INT NULL,
    ADD COLUMN id_salida INT NULL,
    ADD CONSTRAINT fk_detalle_entradas FOREIGN KEY (id_entrada) REFERENCES entradas(id_entrada),
    ADD CONSTRAINT fk_detalle_salidas FOREIGN KEY (id_salida) REFERENCES salidas(id_salida),
    ADD CONSTRAINT ck_detalle_documento CHECK (id_entrada IS NULL OR id_salida IS NULL);

UPDATE detalle_movimientos AS detalle
JOIN migracion_documentos AS documento ON documento.id_movimiento = detalle.id_movimiento
SET detalle.id_entrada = documento.id_entrada, detalle.id_salida = documento.id_salida;

DROP TEMPORARY TABLE migracion_documentos;

ALTER TABLE entradas DROP FOREIGN KEY fk_entradas_movimientos, DROP COLUMN id_movimiento;
ALTER TABLE salidas DROP FOREIGN KEY fk_salidas_movimientos, DROP COLUMN id_movimiento;

CREATE TABLE producto_proveedores (
    id_producto INT NOT NULL,
    id_proveedor INT NOT NULL,
    PRIMARY KEY (id_producto, id_proveedor),
    CONSTRAINT fk_alternativos_producto FOREIGN KEY (id_producto)
        REFERENCES productos(id_producto) ON DELETE CASCADE,
    CONSTRAINT fk_alternativos_proveedor FOREIGN KEY (id_proveedor)
        REFERENCES proveedores(id_proveedor) ON DELETE CASCADE
);

SET @sql_password = IF(
    EXISTS(SELECT 1 FROM information_schema.columns
           WHERE table_schema = DATABASE() AND table_name = 'usuarios' AND column_name = 'password'),
    'SELECT 1',
    'ALTER TABLE usuarios ADD COLUMN password VARCHAR(60) NULL'
);
PREPARE agregar_password FROM @sql_password;
EXECUTE agregar_password;
DEALLOCATE PREPARE agregar_password;

ALTER TABLE usuarios MODIFY rut VARCHAR(12) NULL;
UPDATE usuarios SET rut = NULLIF(UPPER(REPLACE(REPLACE(TRIM(rut), '.', ''), '-', '')), '');
UPDATE usuarios SET correo = LOWER(TRIM(correo));

ALTER TABLE usuarios
    ADD CONSTRAINT uq_usuarios_rut UNIQUE (rut),
    ADD CONSTRAINT uq_usuarios_correo UNIQUE (correo),
    ADD CONSTRAINT fk_usuarios_paises FOREIGN KEY (pais) REFERENCES paises(id_pais);
