from mysql.connector import IntegrityError
from app.database import obtener_conexion
from app.validators.validador_producto import validar_datos_producto
from app.models.producto_modelo import ProductoModelo

class ProductoServicio:
    """Lógica de negocio y control transaccional para la gestión de productos e inventario."""

    @staticmethod
    def listar_productos():
        conn = None
        cursor = None
        try:
            conn = obtener_conexion()
            cursor = conn.cursor()
            productos = ProductoModelo.obtener_todos(cursor)
            return productos
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    @staticmethod
    def obtener_producto(id_producto):
        conn = None
        cursor = None
        try:
            conn = obtener_conexion()
            cursor = conn.cursor()
            producto = ProductoModelo.obtener_por_id(cursor, id_producto)
            return producto
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    @staticmethod
    def registrar_producto(data):
        datos_validados = validar_datos_producto(data, es_actualizacion=False)
        conn = None
        cursor = None
        try:
            conn = obtener_conexion()
            cursor = conn.cursor()
            
            # Inserción atómica en productos y luego inventario
            id_prod = ProductoModelo.insertar_producto(cursor, datos_validados)
            ProductoModelo.insertar_inventario(cursor, id_prod, datos_validados)
            
            conn.commit()
            return ProductoModelo.obtener_por_id(cursor, id_prod)
        except IntegrityError as e:
            if conn:
                conn.rollback()
            if e.errno == 1062:
                raise ValueError("Ya existe un producto registrado con este código SKU.")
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

    @staticmethod
    def actualizar_producto(id_producto, data):
        datos_validados = validar_datos_producto(data, es_actualizacion=True)
        conn = None
        cursor = None
        try:
            conn = obtener_conexion()
            cursor = conn.cursor()
            
            # Verificar existencia previa
            existente = ProductoModelo.obtener_por_id(cursor, id_producto)
            if not existente:
                return None

            ProductoModelo.actualizar_producto_e_inventario(cursor, id_producto, datos_validados)
            conn.commit()
            
            return ProductoModelo.obtener_por_id(cursor, id_producto)
        except IntegrityError as e:
            if conn:
                conn.rollback()
            if e.errno == 1062:
                raise ValueError("El código SKU especificado ya pertenece a otro producto.")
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

    @staticmethod
    def eliminar_producto(id_producto):
        conn = None
        cursor = None
        try:
            conn = obtener_conexion()
            cursor = conn.cursor()
            
            existente = ProductoModelo.obtener_por_id(cursor, id_producto)
            if not existente:
                return False

            ProductoModelo.eliminar_producto_e_inventario(cursor, id_producto)
            conn.commit()
            return True
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
