import sqlite3
from utils.helpers import imprimir_error

from config import DB_NAME, TABLE_NAME

def conectar_db():
    """Conecta y devuelve una conexión sqlite3 hacia la DB configurada."""
    return sqlite3.connect(DB_NAME)

def inicializar_db():
    """Crea la tabla productos con las columnas requeridas si no existe."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"""
            CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT
            )
            """
            cursor.execute(sql)
            conn.commit()
    except sqlite3.Error as e:
        imprimir_error(f"Error al inicializar la base de datos: {e}")

def registrar_producto(nombre, descripcion, cantidad, precio, categoria):
    """Inserta un nuevo producto en la tabla. Devuelve True si se inserta exitosamente."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"INSERT INTO {TABLE_NAME} (nombre, descripcion, cantidad, precio, categoria) VALUES (?, ?, ?, ?, ?)"
            cursor.execute(sql, (nombre, descripcion, cantidad, precio, categoria))
            conn.commit()
      
            return cursor.lastrowid is not None
    except sqlite3.Error as e:
        imprimir_error(f"Error al registrar el producto: {e}")
        return False

def obtener_productos():
    """Obtiene todos los productos registrados."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME}")
            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"Error al obtener los productos: {e}")
        return []

def buscar_producto_id(id_prod):
    """Busca un producto por ID y devuelve la fila (o None si no existe)."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME} WHERE id = ?", (id_prod,))
            return cursor.fetchone()
    except sqlite3.Error as e:
        imprimir_error(f"Error al buscar el producto: {e}")
        return None

def buscar_productos_texto(termino):
    """Busca productos por nombre o categoría que contengan el término."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"SELECT * FROM {TABLE_NAME} WHERE nombre LIKE ? OR categoria LIKE ?"
            cursor.execute(sql, (f"%{termino}%", f"%{termino}%"))
            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"Error al buscar: {e}")
        return []

def actualizar_producto(id_prod, nombre, descripcion, cantidad, precio, categoria):
    """Actualiza los datos de un producto por ID. Devuelve True si se modificó alguna fila."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"UPDATE {TABLE_NAME} SET nombre=?, descripcion=?, cantidad=?, precio=?, categoria=? WHERE id=?"
            cursor.execute(sql, (nombre, descripcion, cantidad, precio, categoria, id_prod))
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        imprimir_error(f"Error al actualizar el producto: {e}")
        return False

def eliminar_producto(id_prod):
    """Elimina un producto por ID. Devuelve True si se eliminó al menos una fila."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"DELETE FROM {TABLE_NAME} WHERE id=?", (id_prod,))
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        imprimir_error(f"Error al eliminar: {e}")
        return False

def reporte_bajo_stock(limite):
    """Devuelve la lista de productos cuya cantidad es menor o igual al límite."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME} WHERE cantidad <= ?", (limite,))
            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"Error al generar el reporte: {e}")
        return []








