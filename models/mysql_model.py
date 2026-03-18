import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    'host':     os.getenv('MYSQL_HOST', '127.0.0.1'),
    'port':     int(os.getenv('MYSQL_PORT', 3306)),
    'user':     os.getenv('MYSQL_USER', 'root'),
    'password': os.getenv('MYSQL_PASSWORD', ''),
}

DB_NAME = os.getenv('MYSQL_DATABASE', 'acortador_db')

def get_mysql_connection():
    return mysql.connector.connect(**DB_CONFIG, database=DB_NAME)

def init_mysql():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute(
        f"CREATE DATABASE IF NOT EXISTS {DB_NAME} "
        "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
    )
    cursor.execute(f"USE {DB_NAME}")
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
