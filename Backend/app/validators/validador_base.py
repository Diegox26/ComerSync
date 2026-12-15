import re

def validar_objeto_json(data):
    """
    Valida que la carga útil recibida sea un diccionario JSON válido.
    """
    if not isinstance(data, dict):
        raise TypeError("El cuerpo de la solicitud debe ser un objeto JSON válido.")
    return data

def validar_texto_obligatorio(valor, nombre_campo, min_longitud=1):
    """
    Valida que un campo de texto sea obligatorio, no vacío y cumpla con la longitud mínima.
    """
    if valor is None:
        raise ValueError(f"El campo '{nombre_campo}' es obligatorio.")
    texto = str(valor).strip()
    if not texto:
        raise ValueError(f"El campo '{nombre_campo}' no puede estar vacío.")
    if len(texto) < min_longitud:
        raise ValueError(f"El campo '{nombre_campo}' debe contener al menos {min_longitud} carácter(es).")
    return texto

def validar_decimal_positivo(valor, nombre_campo):
    """
    Valida que un valor numérico sea estrictamente mayor a 0 (para precios, etc.).
    """
    if valor is None:
        raise ValueError(f"El campo '{nombre_campo}' es obligatorio.")
    try:
        num = float(valor)
    except (ValueError, TypeError):
        raise ValueError(f"El campo '{nombre_campo}' debe ser un valor numérico válido.")
    
    if num <= 0.0:
        raise ValueError(f"Regla de negocio violada: El campo '{nombre_campo}' debe ser estrictamente mayor a 0.")
    return round(num, 2)

def validar_entero_no_negativo(valor, nombre_campo):
    """
    Valida que un valor numérico sea un entero mayor o igual a 0 (para stock, etc.).
    """
    if valor is None:
        raise ValueError(f"El campo '{nombre_campo}' es obligatorio.")
    try:
        entero = int(valor)
    except (ValueError, TypeError):
        raise ValueError(f"El campo '{nombre_campo}' debe ser un número entero.")
    
    if entero < 0:
        raise ValueError(f"Regla de negocio violada: El campo '{nombre_campo}' no puede ser un valor negativo.")
    return entero
