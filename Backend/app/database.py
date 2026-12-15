import mysql.connector
from mysql.connector import Error
from app.config import Config

def obtener_conexion():
    """
    Establece y retorna una nueva conexión a la base de datos MySQL/MariaDB
    empleando la configuración establecida en Config.
    """
    try:
        conexion = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME,
            port=Config.DB_PORT,
            charset='utf8mb4',
            use_unicode=True,
            autocommit=False
        )
        if conexion.is_connected():
            return conexion
    except Error as error_db:
        print(f"[ERROR CRÍTICO] Fallo al conectar con MySQL ({Config.DB_HOST}:{Config.DB_PORT}/{Config.DB_NAME}): {error_db}")
        raise error_db
