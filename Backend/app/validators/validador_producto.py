from app.validators.validador_base import (
    validar_objeto_json,
    validar_texto_obligatorio,
    validar_decimal_positivo,
    validar_entero_no_negativo
)

def validar_datos_producto(data, es_actualizacion=False):
    """
    Valida y normaliza la carga útil correspondiente a un producto e inventario.
    """
    validar_objeto_json(data)
    datos_limpios = {}

    # 1. Validación de SKU
    if not es_actualizacion:
        sku = validar_texto_obligatorio(data.get('codigo_sku'), 'codigo_sku', min_longitud=2)
        datos_limpios['codigo_sku'] = sku.upper()
    else:
        if 'codigo_sku' in data and data['codigo_sku'] is not None:
            sku = str(data['codigo_sku']).strip()
            if sku:
                datos_limpios['codigo_sku'] = sku.upper()

    # 2. Validación de Nombre
    if not es_actualizacion or 'nombre' in data:
        nombre = validar_texto_obligatorio(data.get('nombre'), 'nombre', min_longitud=3)
        datos_limpios['nombre'] = nombre

    # 3. Validación de Descripción (Opcional)
    if 'descripcion' in data:
        desc = data.get('descripcion')
        datos_limpios['descripcion'] = str(desc).strip() if desc else None

    # 4. Validación de Precio
    if not es_actualizacion or 'precio' in data:
        precio = validar_decimal_positivo(data.get('precio'), 'precio')
        datos_limpios['precio'] = precio

    # 5. Validación de Stock Actual
    if not es_actualizacion or 'stock_actual' in data:
        stock_actual = validar_entero_no_negativo(data.get('stock_actual'), 'stock_actual')
        datos_limpios['stock_actual'] = stock_actual

    # 6. Validación de Stock Mínimo
    if not es_actualizacion or 'stock_minimo' in data:
        stock_min = validar_entero_no_negativo(data.get('stock_minimo', 0), 'stock_minimo')
        datos_limpios['stock_minimo'] = stock_min

    # 7. Validación de Ubicación en Bodega
    if not es_actualizacion or 'ubicacion_bodega' in data:
        ubicacion = data.get('ubicacion_bodega')
        datos_limpios['ubicacion_bodega'] = str(ubicacion).strip().upper() if ubicacion else 'BOD-GEN'

    return datos_limpios
