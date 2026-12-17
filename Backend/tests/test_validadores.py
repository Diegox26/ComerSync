import pytest
from app.validators.validador_producto import validar_datos_producto
from app.validators.validador_cliente import validar_datos_cliente


def test_producto_valido_exitoso():
    payload = {
        "codigo_sku": "sku-abc-01",
        "nombre": "Teclado Mecanico",
        "descripcion": "Switches rojos",
        "precio": 185000.5,
        "stock_actual": 10,
        "stock_minimo": 3,
        "ubicacion_bodega": "bodega a",
    }
    res = validar_datos_producto(payload)
    assert res["codigo_sku"] == "SKU-ABC-01"
    assert res["precio"] == 185000.5
    assert res["stock_actual"] == 10
    assert res["stock_minimo"] == 3
    assert res["ubicacion_bodega"] == "BODEGA A"


def test_producto_precio_cero_lanza_excepcion():
    payload = {
        "codigo_sku": "SKU-001",
        "nombre": "Mouse Optico",
        "precio": 0,
        "stock_actual": 5,
    }
    with pytest.raises(ValueError, match="mayor a 0"):
        validar_datos_producto(payload)


def test_producto_precio_negativo_lanza_excepcion():
    payload = {
        "codigo_sku": "SKU-002",
        "nombre": "Mouse Optico",
        "precio": -50.0,
        "stock_actual": 5,
    }
    with pytest.raises(ValueError, match="mayor a 0"):
        validar_datos_producto(payload)


def test_producto_stock_negativo_lanza_excepcion():
    payload = {
        "codigo_sku": "SKU-003",
        "nombre": "Monitor LED",
        "precio": 500000,
        "stock_actual": -1,
    }
    with pytest.raises(ValueError, match="no puede ser negativo"):
        validar_datos_producto(payload)


def test_producto_sku_vacio_lanza_excepcion():
    payload = {
        "codigo_sku": "   ",
        "nombre": "Monitor LED",
        "precio": 500000,
        "stock_actual": 2,
    }
    with pytest.raises(ValueError, match="es obligatorio"):
        validar_datos_producto(payload)


def test_producto_nombre_muy_corto_lanza_excepcion():
    payload = {
        "codigo_sku": "SKU-004",
        "nombre": "AB",
        "precio": 10000,
        "stock_actual": 2,
    }
    with pytest.raises(ValueError, match="al menos 3 caracteres"):
        validar_datos_producto(payload)


def test_producto_actualizacion_valores_por_defecto():
    payload = {
        "nombre": "Mouse Pro",
        "precio": 90000,
        "stock_actual": 5,
    }
    res = validar_datos_producto(payload, es_actualizacion=True)
    assert "codigo_sku" not in res
    assert res["descripcion"] is None
    assert res["stock_minimo"] == 0
    assert res["ubicacion_bodega"] == "BOD-GEN"


def test_cliente_valido_exitoso():
    payload = {
        "numero_documento": "1012345678",
        "nombre_completo": "Sofia Martinez",
        "correo": "SOFIA.MARTINEZ@EMPRESA.COM",
        "telefono": "3157778899",
        "direccion": "Carrera 45 # 12-30",
    }
    res = validar_datos_cliente(payload)
    assert res["numero_documento"] == "1012345678"
    assert res["correo"] == "sofia.martinez@empresa.com"


def test_cliente_documento_no_alfanumerico_lanza_excepcion():
    payload = {
        "numero_documento": "123-456",
        "nombre_completo": "Sofia Martinez",
        "correo": "sofia@empresa.com",
    }
    with pytest.raises(ValueError, match="alfanumérico"):
        validar_datos_cliente(payload)


def test_cliente_correo_invalido_lanza_excepcion():
    payload = {
        "numero_documento": "1012345678",
        "nombre_completo": "Sofia Martinez",
        "correo": "correo-sin-arroba",
    }
    with pytest.raises(ValueError, match="no es válido"):
        validar_datos_cliente(payload)