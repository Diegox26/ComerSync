import pymysql
from pymysql import MySQLError
from app.config import Config

def obtener_conexion():
    """
    Establece y retorna una nueva conexión a la base de datos MySQL/MariaDB
    empleando PyMySQL con DictCursor y configuración centralizada.
    """
    try:
        conexion = pymysql.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME,
            port=Config.DB_PORT,
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=False
        )
        return conexion
    except MySQLError as error_db:
        print(f"[ERROR CRÍTICO] Fallo al conectar con MySQL ({Config.DB_HOST}:{Config.DB_PORT}/{Config.DB_NAME}): {error_db}")
        raise error_db

