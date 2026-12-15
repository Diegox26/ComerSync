import re
from app.validators.validador_base import (
    validar_objeto_json,
    validar_texto_obligatorio
)

REGEX_CORREO = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'

def validar_datos_cliente(data):
    """
    Valida y normaliza la carga útil correspondiente a un cliente.
    """
    validar_objeto_json(data)
    datos_limpios = {}

    # 1. Número de documento
    doc = validar_texto_obligatorio(data.get('numero_documento'), 'numero_documento', min_longitud=5)
    if not str(doc).isalnum():
        raise ValueError("El campo 'numero_documento' debe ser alfanumérico.")
    datos_limpios['numero_documento'] = str(doc).strip()

    # 2. Nombre completo
    nombre = validar_texto_obligatorio(data.get('nombre_completo'), 'nombre_completo', min_longitud=3)
    datos_limpios['nombre_completo'] = nombre

    # 3. Correo electrónico
    correo = validar_texto_obligatorio(data.get('correo'), 'correo', min_longitud=5)
    correo_limpio = str(correo).strip().lower()
    if not re.match(REGEX_CORREO, correo_limpio):
        raise ValueError("El formato del correo electrónico no es válido.")
    datos_limpios['correo'] = correo_limpio

    # 4. Teléfono (Opcional)
    telefono = data.get('telefono')
    datos_limpios['telefono'] = str(telefono).strip() if telefono else None

    # 5. Ciudad (Default 'Bogotá D.C.')
    ciudad = data.get('ciudad')
    datos_limpios['ciudad'] = str(ciudad).strip() if ciudad else 'Bogotá D.C.'

    return datos_limpios
