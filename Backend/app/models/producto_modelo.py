class ProductoModelo:
    """Repositorio SQL para la entidad Producto e Inventario con consultas parametrizadas."""

    @staticmethod
    def obtener_todos(cursor):
        query = """
            SELECT 
                p.id_producto,
                p.codigo_sku,
                p.nombre,
                p.descripcion,
                p.precio,
                p.fecha_registro,
                i.id_inventario,
                i.stock_actual,
                i.stock_minimo,
                i.ubicacion_bodega,
                i.ultima_actualizacion
            FROM productos p
            INNER JOIN inventario i ON p.id_producto = i.id_producto
            ORDER BY p.id_producto DESC
        """
        cursor.execute(query)
        return cursor.fetchall()

    @staticmethod
    def obtener_por_id(cursor, id_producto):
        query = """
            SELECT 
                p.id_producto,
                p.codigo_sku,
                p.nombre,
                p.descripcion,
                p.precio,
                p.fecha_registro,
                i.id_inventario,
                i.stock_actual,
                i.stock_minimo,
                i.ubicacion_bodega,
                i.ultima_actualizacion
            FROM productos p
            INNER JOIN inventario i ON p.id_producto = i.id_producto
            WHERE p.id_producto = %s
        """
        cursor.execute(query, (id_producto,))
        return cursor.fetchone()

    @staticmethod
    def insertar_producto(cursor, datos):
        query = """
            INSERT INTO productos (codigo_sku, nombre, descripcion, precio)
            VALUES (%s, %s, %s, %s)
        """
        valores = (
            datos.get('codigo_sku'),
            datos.get('nombre'),
            datos.get('descripcion'),
            datos.get('precio')
        )
        cursor.execute(query, valores)
        return cursor.lastrowid

    @staticmethod
    def insertar_inventario(cursor, id_producto, datos):
        query = """
            INSERT INTO inventario (id_producto, stock_actual, stock_minimo, ubicacion_bodega)
            VALUES (%s, %s, %s, %s)
        """
        valores = (
            id_producto,
            datos.get('stock_actual', 0),
            datos.get('stock_minimo', 0),
            datos.get('ubicacion_bodega', 'BOD-GEN')
        )
        cursor.execute(query, valores)
        return cursor.lastrowid

    @staticmethod
    def actualizar_producto_e_inventario(cursor, id_producto, datos):
        campos_prod = []
        valores_prod = []
        for campo in ['codigo_sku', 'nombre', 'descripcion', 'precio']:
            if campo in datos:
                campos_prod.append(f"{campo} = %s")
                valores_prod.append(datos[campo])
        
        if campos_prod:
            valores_prod.append(id_producto)
            query_prod = f"UPDATE productos SET {', '.join(campos_prod)} WHERE id_producto = %s"
            cursor.execute(query_prod, tuple(valores_prod))

        campos_inv = []
        valores_inv = []
        for campo in ['stock_actual', 'stock_minimo', 'ubicacion_bodega']:
            if campo in datos:
                campos_inv.append(f"{campo} = %s")
                valores_inv.append(datos[campo])
        
        if campos_inv:
            valores_inv.append(id_producto)
            query_inv = f"UPDATE inventario SET {', '.join(campos_inv)} WHERE id_producto = %s"
            cursor.execute(query_inv, tuple(valores_inv))

        return True

    @staticmethod
    def eliminar_producto_e_inventario(cursor, id_producto):
        cursor.execute("DELETE FROM inventario WHERE id_producto = %s", (id_producto,))
        cursor.execute("DELETE FROM productos WHERE id_producto = %s", (id_producto,))
        return True

