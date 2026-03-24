import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

class EnlaceMySQL:

    def __init__(self):
        self.config = {
            'host':     os.getenv('MYSQL_HOST', '127.0.0.1'),
            'port':     int(os.getenv('MYSQL_PORT', 3306)),
            'user':     os.getenv('MYSQL_USER', 'root'),
            'password': os.getenv('MYSQL_PASSWORD', ''),
        }
        self.db_name = os.getenv('MYSQL_DATABASE', 'acortador_db')

    def get_connection(self):
        return mysql.connector.connect(**self.config, database=self.db_name)

    def init_db(self):
        conn = mysql.connector.connect(**self.config)
        cursor = conn.cursor()
        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS {self.db_name} "
            "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
        )
        cursor.execute(f"USE {self.db_name}")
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

    def ya_existe(self, url_original):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM enlaces WHERE url_original = %s', (url_original,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result is not None

    def guardar(self, enlace_id, url_original, url_corta):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO enlaces (id, url_original, url_corta) VALUES (%s, %s, %s)',
            (enlace_id, url_original, url_corta)
        )
        conn.commit()
        cursor.close()
        conn.close()

    def obtener_todos(self):
        conn = self.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT id, url_original, url_corta FROM enlaces ORDER BY fecha_creacion DESC')
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows

    def buscar_por_codigo(self, codigo):
        conn = self.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT url_original FROM enlaces WHERE id = %s', (codigo,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    def eliminar(self, enlace_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM enlaces WHERE id = %s', (enlace_id,))
        conn.commit()
        cursor.close()
        conn.close()
