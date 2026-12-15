from flask import Blueprint, request, jsonify
from app.services.cliente_servicio import ClienteServicio

cliente_bp = Blueprint('cliente_bp', __name__, url_prefix='/api/clientes')

@cliente_bp.route('', methods=['GET'])
def listar_clientes():
    try:
        clientes = ClienteServicio.listar_clientes()
        return jsonify({
            "exito": True,
            "mensaje": "Clientes recuperados exitosamente.",
            "datos": clientes
        }), 200
    except Exception as e:
        return jsonify({
            "exito": False,
            "mensaje": f"Error interno al listar clientes: {str(e)}",
            "datos": None
        }), 500

@cliente_bp.route('', methods=['POST'])
def registrar_cliente():
    try:
        data = request.get_json(silent=True)
        if data is None:
            return jsonify({
                "exito": False,
                "mensaje": "El cuerpo de la solicitud debe ser un JSON válido.",
                "datos": None
            }), 400

        cliente_nuevo = ClienteServicio.registrar_cliente(data)
        return jsonify({
            "exito": True,
            "mensaje": "Cliente registrado exitosamente.",
            "datos": cliente_nuevo
        }), 201
    except (ValueError, TypeError) as e:
        return jsonify({
            "exito": False,
            "mensaje": str(e),
            "datos": None
        }), 400
    except Exception as e:
        mensaje = str(e)
        if "documento" in mensaje.lower() or "correo" in mensaje.lower() or "duplicado" in mensaje.lower():
            return jsonify({
                "exito": False,
                "mensaje": mensaje,
                "datos": None
            }), 409
        return jsonify({
            "exito": False,
            "mensaje": f"Error interno al registrar el cliente: {mensaje}",
            "datos": None
        }), 500
