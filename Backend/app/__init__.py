from flask import Flask, jsonify
from flask_cors import CORS
from app.config import Config
from app.database import obtener_conexion
from app.routers.producto_router import producto_bp
from app.routers.cliente_router import cliente_bp

def create_app(config_class=Config):
    """
    Factoría de aplicaciones Flask (Application Factory Pattern).
    Configura extensiones, blueprints, health-checks y manejadores globales de errores.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Configuración de CORS
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Registro de Blueprints
    app.register_blueprint(producto_bp)
    app.register_blueprint(cliente_bp)

    # Endpoint de verificación de salud y conexión a base de datos
    @app.route('/api/health', methods=['GET'])
    def health_check():
        db_status = "Desconectado"
        try:
            conn = obtener_conexion()
            if conn and conn.is_connected():
                cursor = conn.cursor()
                cursor.execute("SELECT 1")
                cursor.fetchone()
                cursor.close()
                conn.close()
                db_status = "Conectado exitosamente"
        except Exception as e:
            db_status = f"Error de conexión: {str(e)}"
            
        return jsonify({
            "exito": True,
            "mensaje": "Servicio funcionando correctamente.",
            "datos": {
                "estado_servidor": "activo",
                "base_datos": db_status
            }
        }), 200

    # Manejadores globales de errores HTTP en formato JSON
    @app.errorhandler(400)
    def error_bad_request(e):
        return jsonify({
            "exito": False,
            "mensaje": "Solicitud incorrecta o mal formada (Bad Request).",
            "datos": None
        }), 400

    @app.errorhandler(404)
    def error_not_found(e):
        return jsonify({
            "exito": False,
            "mensaje": "El recurso solicitado no fue encontrado.",
            "datos": None
        }), 404

    @app.errorhandler(405)
    def error_method_not_allowed(e):
        return jsonify({
            "exito": False,
            "mensaje": "Método HTTP no permitido para esta ruta.",
            "datos": None
        }), 405

    @app.errorhandler(500)
    def error_internal_server(e):
        return jsonify({
            "exito": False,
            "mensaje": "Error interno en el servidor.",
            "datos": None
        }), 500

    return app
