from mysql.connector import IntegrityError
from app.database import obtener_conexion
from app.validators.validador_cliente import validar_datos_cliente
from app.models.cliente_modelo import ClienteModelo

class ClienteServicio:
    """Lógica de negocio y control transaccional para la gestión de clientes."""

    @staticmethod
    def listar_clientes():
        conn = None
        cursor = None
        try:
            conn = obtener_conexion()
            cursor = conn.cursor()
            clientes = ClienteModelo.obtener_todos(cursor)
            return clientes
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    @staticmethod
    def registrar_cliente(data):
        datos_validados = validar_datos_cliente(data)
        conn = None
        cursor = None
        try:
            conn = obtener_conexion()
            cursor = conn.cursor()
            
            id_cli = ClienteModelo.insertar_cliente(cursor, datos_validados)
            conn.commit()
            
            # Recuperar el cliente recién insertado
            cursor.execute("SELECT id_cliente, numero_documento, nombre_completo, correo, telefono, ciudad, fecha_registro FROM clientes WHERE id_cliente = %s", (id_cli,))
            fila = cursor.fetchone()
            columnas = [col[0] for col in cursor.description]
            return dict(zip(columnas, fila))
        except IntegrityError as e:
            if conn:
                conn.rollback()
            if e.errno == 1062:
                raise ValueError("Ya existe un cliente registrado con este número de documento o correo electrónico.")
            raise e
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
