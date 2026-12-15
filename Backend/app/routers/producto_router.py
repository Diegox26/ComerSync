from flask import Blueprint, request, jsonify
from app.services.producto_servicio import ProductoServicio

producto_bp = Blueprint('producto_bp', __name__, url_prefix='/api/productos')

@producto_bp.route('', methods=['GET'])
def listar_productos():
    try:
        productos = ProductoServicio.listar_productos()
        return jsonify({
            "exito": True,
            "mensaje": "Productos recuperados exitosamente.",
            "datos": productos
        }), 200
    except Exception as e:
        return jsonify({
            "exito": False,
            "mensaje": f"Error interno al listar productos: {str(e)}",
            "datos": None
        }), 500

@producto_bp.route('/<int:id_producto>', methods=['GET'])
def obtener_producto(id_producto):
    try:
        producto = ProductoServicio.obtener_producto(id_producto)
        if not producto:
            return jsonify({
                "exito": False,
                "mensaje": f"No se encontró ningún producto con ID {id_producto}.",
                "datos": None
            }), 404
        return jsonify({
            "exito": True,
            "mensaje": "Producto encontrado exitosamente.",
            "datos": producto
        }), 200
    except Exception as e:
        return jsonify({
            "exito": False,
            "mensaje": f"Error interno al obtener el producto: {str(e)}",
            "datos": None
        }), 500

@producto_bp.route('', methods=['POST'])
def registrar_producto():
    try:
        data = request.get_json(silent=True)
        if data is None:
            return jsonify({
                "exito": False,
                "mensaje": "El cuerpo de la solicitud debe ser un JSON válido.",
                "datos": None
            }), 400
        
        producto_nuevo = ProductoServicio.registrar_producto(data)
        return jsonify({
            "exito": True,
            "mensaje": "Producto e inventario registrados exitosamente.",
            "datos": producto_nuevo
        }), 201
    except (ValueError, TypeError) as e:
        return jsonify({
            "exito": False,
            "mensaje": str(e),
            "datos": None
        }), 400
    except Exception as e:
        mensaje = str(e)
        if "SKU" in mensaje or "duplicado" in mensaje.lower():
            return jsonify({
                "exito": False,
                "mensaje": mensaje,
                "datos": None
            }), 409
        return jsonify({
            "exito": False,
            "mensaje": f"Error interno al registrar el producto: {mensaje}",
            "datos": None
        }), 500

@producto_bp.route('/<int:id_producto>', methods=['PUT'])
def actualizar_producto(id_producto):
    try:
        data = request.get_json(silent=True)
        if data is None:
            return jsonify({
                "exito": False,
                "mensaje": "El cuerpo de la solicitud debe ser un JSON válido.",
                "datos": None
            }), 400

        producto_actualizado = ProductoServicio.actualizar_producto(id_producto, data)
        if not producto_actualizado:
            return jsonify({
                "exito": False,
                "mensaje": f"No se encontró ningún producto con ID {id_producto} para actualizar.",
                "datos": None
            }), 404

        return jsonify({
            "exito": True,
            "mensaje": "Producto e inventario actualizados exitosamente.",
            "datos": producto_actualizado
        }), 200
    except (ValueError, TypeError) as e:
        return jsonify({
            "exito": False,
            "mensaje": str(e),
            "datos": None
        }), 400
    except Exception as e:
        mensaje = str(e)
        if "SKU" in mensaje or "duplicado" in mensaje.lower():
            return jsonify({
                "exito": False,
                "mensaje": mensaje,
                "datos": None
            }), 409
        return jsonify({
            "exito": False,
            "mensaje": f"Error interno al actualizar el producto: {mensaje}",
            "datos": None
        }), 500

@producto_bp.route('/<int:id_producto>', methods=['DELETE'])
def eliminar_producto(id_producto):
    try:
        eliminado = ProductoServicio.eliminar_producto(id_producto)
        if not eliminado:
            return jsonify({
                "exito": False,
                "mensaje": f"No se encontró ningún producto con ID {id_producto} para eliminar.",
                "datos": None
            }), 404

        return jsonify({
            "exito": True,
            "mensaje": "Producto e inventario eliminados exitosamente.",
            "datos": None
        }), 200
    except Exception as e:
        return jsonify({
            "exito": False,
            "mensaje": f"Error interno al eliminar el producto: {str(e)}",
            "datos": None
        }), 500
