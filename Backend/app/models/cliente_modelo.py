class ClienteModelo:
    """Repositorio SQL para la entidad Cliente con consultas parametrizadas."""

    @staticmethod
    def obtener_todos(cursor):
        query = """
            SELECT 
                id_cliente,
                numero_documento,
                nombre_completo,
                correo,
                telefono,
                ciudad,
                fecha_registro
            FROM clientes
            ORDER BY id_cliente DESC
        """
        cursor.execute(query)
        columnas = [col[0] for col in cursor.description]
        resultados = []
        for fila in cursor.fetchall():
            resultados.append(dict(zip(columnas, fila)))
        return resultados

    @staticmethod
    def insertar_cliente(cursor, datos):
        query = """
            INSERT INTO clientes (numero_documento, nombre_completo, correo, telefono, ciudad)
            VALUES (%s, %s, %s, %s, %s)
        """
        valores = (
            datos.get('numero_documento'),
            datos.get('nombre_completo'),
            datos.get('correo'),
            datos.get('telefono'),
            datos.get('ciudad', 'Bogotá D.C.')
        )
        cursor.execute(query, valores)
        return cursor.lastrowid
