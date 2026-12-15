import os
from app import create_app

app = create_app()

if __name__ == '__main__':
    host = os.getenv('HOST', '0.0.0.0')
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'True').lower() in ('true', '1', 't', 'yes')
    
    print(f"[INFO] Iniciando servidor Flask en {host}:{port} (Debug={debug})...")
    app.run(host=host, port=port, debug=debug)
