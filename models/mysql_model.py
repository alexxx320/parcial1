import mysql.connector

# Configuración de conexión
DB_CONFIG = {
    'host': '127.0.0.1',
    'port': 3306,
    'user': 'root',
    'password': '123456',
}

def get_mysql_connection():
    return mysql.connector.connect(
        **DB_CONFIG,
        database='acortador_db'
    )

def init_mysql():
    # Conectar SIN base de datos para crearla si no existe
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    cursor.execute(
        "CREATE DATABASE IF NOT EXISTS acortador_db "
        "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
    )
    cursor.execute("USE acortador_db")

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS enlaces (
            id             VARCHAR(8)   PRIMARY KEY,
            url_original   TEXT         NOT NULL,
            url_corta      VARCHAR(100) NOT NULL,
            fecha_creacion TIMESTAMP    DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    cursor.close()
    conn.close()

def enlace_ya_existe(url_original):
    conn = get_mysql_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM enlaces WHERE url_original = %s', (url_original,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result is not None

def guardar_enlace_mysql(enlace_id, url_original, url_corta):
    conn = get_mysql_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO enlaces (id, url_original, url_corta) VALUES (%s, %s, %s)',
        (enlace_id, url_original, url_corta)
    )
    conn.commit()
    cursor.close()
    conn.close()

def obtener_todos_mysql():
    conn = get_mysql_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT id, url_original, url_corta FROM enlaces ORDER BY fecha_creacion DESC')
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def buscar_por_codigo(codigo):
    conn = get_mysql_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT url_original FROM enlaces WHERE id = %s', (codigo,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result

def eliminar_enlace_mysql(enlace_id):
    conn = get_mysql_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM enlaces WHERE id = %s', (enlace_id,))
    conn.commit()
    cursor.close()
    conn.close()
