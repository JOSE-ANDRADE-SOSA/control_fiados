import sqlite3


# ==========================================
# CONEXIÓN A SQLITE
# ==========================================

def conectar():
    return sqlite3.connect("database/fiados.db")


# ==========================================
# CREACIÓN DE TABLAS
# ==========================================

def crear_tablas():

    conexion = conectar()
    cursor = conexion.cursor()

    # ======================================
    # CLIENTES
    # ======================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        nombre TEXT NOT NULL,

        telefono TEXT,

        direccion TEXT,

        limite REAL DEFAULT 0,

        activo INTEGER DEFAULT 1

    )
    """)

    # ======================================
    # PRODUCTOS
    # ======================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        codigo TEXT,

        nombre TEXT NOT NULL,

        precio REAL DEFAULT 0,

        existencia INTEGER DEFAULT 0,

        activo INTEGER DEFAULT 1

    )
    """)

    # ======================================
    # FIADOS
    # ======================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS fiados(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        cliente_id INTEGER NOT NULL,

        fecha TEXT NOT NULL,

        total REAL NOT NULL,
                   
        saldo REAL NOT NULL,

        estado TEXT DEFAULT 'PENDIENTE',

        FOREIGN KEY(cliente_id)
        REFERENCES clientes(id)

    )
    """)

    try:
        cursor.execute("""
            ALTER TABLE fiados
            ADD COLUMN archivado INTEGER DEFAULT 0
        """)
    except:
        pass


    # ======================================
    # DETALLE DEL FIADO
    # ======================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS detalle_fiado(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        fiado_id INTEGER NOT NULL,

        producto_id INTEGER NOT NULL,

        cantidad INTEGER NOT NULL,

        precio REAL NOT NULL,

        subtotal REAL NOT NULL,

        FOREIGN KEY(fiado_id)
        REFERENCES fiados(id),

        FOREIGN KEY(producto_id)
        REFERENCES productos(id)

    )
    """)

    # ======================================
    # ABONOS
    # ======================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS abonos(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        fiado_id INTEGER NOT NULL,

        fecha TEXT NOT NULL,

        cantidad REAL NOT NULL,

        FOREIGN KEY(fiado_id)
        REFERENCES fiados(id)

    )
    """)

    conexion.commit()
    conexion.close()

# ========= DOCUMENTO 1 TERMINA AQUÍ =========
# El Documento 2 comenzará con las funciones
# de Clientes.

def guardar_cliente(nombre, telefono, direccion, limite):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO clientes(
            nombre,
            telefono,
            direccion,
            limite
        )
        VALUES (?, ?, ?, ?)
    """, (nombre, telefono, direccion, limite))

    conexion.commit()
    conexion.close()

def actualizar_cliente(id_cliente, nombre, telefono, direccion, limite):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE clientes
        SET
            nombre = ?,
            telefono = ?,
            direccion = ?,
            limite = ?
        WHERE id = ?
    """, (
        nombre,
        telefono,
        direccion,
        limite,
        id_cliente
    ))

    conexion.commit()
    conexion.close()


def obtener_clientes():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            nombre,
            telefono,
            direccion,
            limite
        FROM clientes
        WHERE activo = 1
        ORDER BY nombre
    """)

    datos = cursor.fetchall()

    conexion.close()

    print("CLIENTES ENCONTRADOS:")
    print(datos)

    return datos


def buscar_cliente(id_cliente):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            nombre,
            telefono,
            direccion,
            limite
        FROM clientes
        WHERE id = ?
    """, (id_cliente,))

    cliente = cursor.fetchone()

    conexion.close()

    return cliente


def editar_cliente(id_cliente,
                   nombre,
                   telefono,
                   direccion,
                   limite):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE clientes
        SET
            nombre=?,
            telefono=?,
            direccion=?,
            limite=?
        WHERE id=?
    """, (
        nombre,
        telefono,
        direccion,
        limite,
        id_cliente
    ))

    conexion.commit()
    conexion.close()


def eliminar_cliente(id_cliente):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE clientes
        SET activo = 0
        WHERE id = ?
    """, (id_cliente,))

    conexion.commit()
    conexion.close()

# ========= DOCUMENTO 2 TERMINA AQUÍ =========
# El Documento 3 contendrá las funciones de Productos.

def guardar_producto(codigo, nombre, precio, existencia):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO productos(
            codigo,
            nombre,
            precio,
            existencia
        )
        VALUES (?, ?, ?, ?)
    """, (codigo, nombre, precio, existencia))

    conexion.commit()
    conexion.close()

def actualizar_producto(id_producto, codigo, nombre, precio, existencia):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE productos
        SET
            codigo = ?,
            nombre = ?,
            precio = ?,
            existencia = ?
        WHERE id = ?
    """, (
        codigo,
        nombre,
        precio,
        existencia,
        id_producto
    ))

    conexion.commit()
    conexion.close()


def obtener_productos():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            codigo,
            nombre,
            precio,
            existencia
        FROM productos
        WHERE activo = 1
        ORDER BY nombre
    """)

    datos = cursor.fetchall()

    conexion.close()

    return datos


def buscar_producto(id_producto):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            codigo,
            nombre,
            precio,
            existencia
        FROM productos
        WHERE id = ?
    """, (id_producto,))

    producto = cursor.fetchone()

    conexion.close()

    return producto


def editar_producto(id_producto, codigo, nombre, precio, existencia):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE productos
        SET
            codigo=?,
            nombre=?,
            precio=?,
            existencia=?
        WHERE id=?
    """, (
        codigo,
        nombre,
        precio,
        existencia,
        id_producto
    ))

    conexion.commit()
    conexion.close()


def eliminar_producto(id_producto):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE productos
        SET activo = 0
        WHERE id = ?
    """, (id_producto,))

    conexion.commit()
    conexion.close()


def actualizar_existencia(id_producto, nueva_existencia):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE productos
        SET existencia = ?
        WHERE id = ?
    """, (nueva_existencia, id_producto))

    conexion.commit()
    conexion.close()


def descontar_existencia(id_producto, cantidad):

    producto = buscar_producto(id_producto)

    if producto is None:
        return False

    existencia_actual = producto[4]

    if cantidad > existencia_actual:
        return False

    actualizar_existencia(
        id_producto,
        existencia_actual - cantidad
    )

    return True

# ========= DOCUMENTO 3 TERMINA AQUÍ =========
# El Documento 4 contendrá las funciones de Fiados.

def guardar_fiado(cliente_id, fecha, total, estado="PENDIENTE"):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        '''
        INSERT INTO fiados(
            cliente_id,
            fecha,
            total,
            saldo,
            estado
        )
        VALUES (?, ?, ?, ?, ?)
        ''',
        (
            cliente_id,
            fecha,
            total,
            total,
            estado
        )
    )

    fiado_id = cursor.lastrowid

    conexion.commit()
    conexion.close()

    return fiado_id

def obtener_fiados():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        '''
        SELECT
            f.id,
            c.nombre,
            f.fecha,
            f.total,
            f.estado
        FROM fiados f
        INNER JOIN clientes c
            ON f.cliente_id = c.id
        ORDER BY f.id DESC
        '''
    )

    datos = cursor.fetchall()

    conexion.close()

    return datos


def cambiar_estado_fiado(id_fiado, estado):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        '''
        UPDATE fiados
        SET estado = ?
        WHERE id = ?
        ''',
        (estado, id_fiado)
    )

    conexion.commit()
    conexion.close()

def obtener_fiados_cliente(cliente_id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            fecha,
            total
        FROM fiados
        WHERE cliente_id = ?
        ORDER BY fecha DESC
    """, (cliente_id,))

    datos = cursor.fetchall()

    conexion.close()

    return datos

# ========= DOCUMENTO 4 TERMINA AQUÍ =========
# El Documento 5 contendrá las funciones
# del detalle del fiado.

def obtener_fiados_pendientes(cliente_id):

    conexion = conectar()

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, fecha, total
        FROM fiados
        WHERE cliente_id = ?
        AND archivado = 0
        AND estado = 'PENDIENTE'
        ORDER BY id DESC
    """, (cliente_id,))

    datos = cursor.fetchall()

    conexion.close()

    return datos

def obtener_todos_fiados(cliente_id):

    conexion = conectar()

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, fecha, total
        FROM fiados
        WHERE cliente_id = ?
        AND archivado = 0
        ORDER BY id DESC
    """, (cliente_id,))

    datos = cursor.fetchall()

    conexion.close()

    return datos

def obtener_fiados_archivados(cliente_id):

    conexion = conectar()

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, fecha, total
        FROM fiados
        WHERE cliente_id = ?
        AND archivado = 1
        ORDER BY id DESC
    """, (cliente_id,))

    datos = cursor.fetchall()

    conexion.close()

    return datos

def archivar_fiado(id_fiado):

    conexion = conectar()

    cursor = conexion.cursor()

    cursor.execute("""

        UPDATE fiados

        SET archivado = 1

        WHERE id = ?

    """, (id_fiado,))

    conexion.commit()

    conexion.close()

def restaurar_fiado(id_fiado):

    conexion = conectar()

    cursor = conexion.cursor()

    cursor.execute("""

        UPDATE fiados

        SET archivado = 0

        WHERE id = ?

    """, (id_fiado,))

    conexion.commit()

    conexion.close()

def eliminar_fiado(id_fiado):

    conexion = conectar()

    cursor = conexion.cursor()

    # Primero eliminamos el detalle del fiado
    cursor.execute("""
        DELETE FROM detalle_fiado
        WHERE fiado_id = ?
    """, (id_fiado,))

    # Después eliminamos los abonos
    cursor.execute("""
        DELETE FROM abonos
        WHERE fiado_id = ?
    """, (id_fiado,))

    # Finalmente eliminamos el fiado
    cursor.execute("""
        DELETE FROM fiados
        WHERE id = ?
    """, (id_fiado,))

    conexion.commit()

    conexion.close()    

def guardar_detalle_fiado(fiado_id,
                           producto_id,
                           cantidad,
                           precio,
                           subtotal):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO detalle_fiado(
            fiado_id,
            producto_id,
            cantidad,
            precio,
            subtotal
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        fiado_id,
        producto_id,
        cantidad,
        precio,
        subtotal
    ))

    conexion.commit()
    conexion.close()

def obtener_fiados_pendientes(cliente_id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            fecha,
            total,
            saldo
        FROM fiados
        WHERE cliente_id = ?
        AND estado = 'PENDIENTE'
        ORDER BY fecha
    """, (cliente_id,))

    datos = cursor.fetchall()

    conexion.close()

    return datos

def actualizar_saldo_fiado(fiado_id, nuevo_saldo):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE fiados
        SET saldo = ?
        WHERE id = ?
    """, (
        nuevo_saldo,
        fiado_id
    ))

    conexion.commit()
    conexion.close()

def marcar_fiado_pagado(fiado_id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE fiados
        SET estado = 'PAGADO'
        WHERE id = ?
    """, (fiado_id,))

    conexion.commit()
    conexion.close()

def obtener_fiado(fiado_id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            id,
            cliente_id,
            fecha,
            total,
            saldo,
            estado
        FROM fiados
        WHERE id = ?
    """, (fiado_id,))

    dato = cursor.fetchone()

    conexion.close()

    return dato

def obtener_detalle_fiado(fiado_id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            p.codigo,
            p.nombre,
            d.cantidad,
            d.precio,
            d.subtotal
        FROM detalle_fiado d
        INNER JOIN productos p
            ON d.producto_id = p.id
        WHERE d.fiado_id = ?
        ORDER BY d.id
    """, (fiado_id,))

    datos = cursor.fetchall()

    conexion.close()

    return datos


def calcular_total_fiado(fiado_id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT SUM(subtotal)
        FROM detalle_fiado
        WHERE fiado_id = ?
    """, (fiado_id,))

    total = cursor.fetchone()[0]

    conexion.close()

    if total is None:
        return 0

    return total


def actualizar_total_fiado(fiado_id):

    total = calcular_total_fiado(fiado_id)

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE fiados
        SET total = ?
        WHERE id = ?
    """, (total, fiado_id))

    conexion.commit()
    conexion.close()

    return total


# ========= DOCUMENTO 5 TERMINA AQUÍ =========
# El Documento 6 contendrá las funciones
# para Abonos.

def guardar_abono(fiado_id, fecha, cantidad):

    # Obtener el fiado
    fiado = obtener_fiado(fiado_id)

    if fiado is None:
        return False

    saldo_actual = fiado[4]

    # No permitir abonos mayores al saldo
    if cantidad > saldo_actual:
        return False

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO abonos(
            fiado_id,
            fecha,
            cantidad
        )
        VALUES (?, ?, ?)
    """, (
        fiado_id,
        fecha,
        cantidad
    ))

    conexion.commit()
    conexion.close()

    # Calcular nuevo saldo
    nuevo_saldo = saldo_actual - cantidad

    actualizar_saldo_fiado(
        fiado_id,
        nuevo_saldo
    )

    # Si ya terminó de pagar
    if nuevo_saldo <= 0:

        marcar_fiado_pagado(
            fiado_id
        )

    return True

def obtener_abonos(fiado_id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            fecha,
            cantidad
        FROM abonos
        WHERE fiado_id = ?
        ORDER BY fecha
    """, (fiado_id,))

    datos = cursor.fetchall()

    conexion.close()

    return datos


def obtener_historial_abonos(fiado_id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            fecha,
            cantidad
        FROM abonos
        WHERE fiado_id = ?
        ORDER BY fecha ASC
    """, (fiado_id,))

    historial = cursor.fetchall()

    conexion.close()

    return historial


def total_abonado(fiado_id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT SUM(cantidad)
        FROM abonos
        WHERE fiado_id = ?
    """, (fiado_id,))

    total = cursor.fetchone()[0]

    conexion.close()

    if total is None:
        return 0

    return total


def saldo_fiado(fiado_id):

    fiado = obtener_fiado(fiado_id)

    if fiado is None:
        return 0

    return fiado[4]


def obtener_saldo_cliente(cliente_id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT SUM(total)
        FROM fiados
        WHERE cliente_id = ?
        AND estado='PENDIENTE'
    """, (cliente_id,))

    deuda = cursor.fetchone()[0]

    conexion.close()

    if deuda is None:
        return 0

    return deuda

# ========= DOCUMENTO 6 TERMINA AQUÍ =========
# El Documento 7 contendrá reportes y
# funciones auxiliares.

def contar_clientes():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM clientes
        WHERE activo = 1
    """)

    total = cursor.fetchone()[0]

    conexion.close()

    return total

def contar_fiados_pendientes():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM fiados
        WHERE archivado = 0
    """)

    total = cursor.fetchone()[0]

    conexion.close()

    return total


def contar_productos():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM productos
        WHERE activo = 1
    """)

    total = cursor.fetchone()[0]

    conexion.close()

    return total


def total_fiados_pendientes():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT SUM(total)
        FROM fiados
        WHERE estado='PENDIENTE'
    """)

    total = cursor.fetchone()[0]

    conexion.close()

    return total if total else 0

def saldo_cliente(cliente_id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT SUM(saldo)
        FROM fiados
        WHERE cliente_id = ?
        AND estado = 'PENDIENTE'
    """, (cliente_id,))

    saldo = cursor.fetchone()[0]

    conexion.close()

    return saldo if saldo else 0


def productos_bajo_existencia(minimo=5):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT
            codigo,
            nombre,
            existencia
        FROM productos
        WHERE existencia <= ?
          AND activo = 1
        ORDER BY existencia
    """, (minimo,))

    datos = cursor.fetchall()

    conexion.close()

    return datos


def cerrar_conexion(conexion):

    if conexion:
        conexion.close()

def archivar_fiado(id_fiado):

    conexion = conectar()

    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE fiados
        SET archivado = 1
        WHERE id = ?
    """, (id_fiado,))

    conexion.commit()

    conexion.close()


def desarchivar_fiado(id_fiado):

    conexion = conectar()

    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE fiados
        SET archivado = 0
        WHERE id = ?
    """, (id_fiado,))

    conexion.commit()

    conexion.close()

def eliminar_fiado(id_fiado):

    print("****************************************")
    print("ENTRÉ A eliminar_fiado NUEVO")

    conexion = conectar()

    cursor = conexion.cursor()

    ...

    conexion = conectar()

    cursor = conexion.cursor()

    cursor.execute("""
        DELETE FROM detalle_fiado
        WHERE fiado_id = ?
    """, (id_fiado,))

    cursor.execute("""
        DELETE FROM abonos
        WHERE fiado_id = ?
    """, (id_fiado,))

    cursor.execute("""
        DELETE FROM fiados
        WHERE id = ?
    """, (id_fiado,))

    conexion.commit()

    conexion.close()