import os
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env si existe
load_dotenv()

class Config:
    """Configuración centralizada de la aplicación utilizando variables de entorno."""
    SECRET_KEY = os.getenv('SECRET_KEY', 'clave-secreta-desarrollo-comersync')
    DB_HOST = os.getenv('DB_HOST', '127.0.0.1')
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')
    DB_NAME = os.getenv('DB_NAME', 'comercial_recuperacion')
    DB_PORT = int(os.getenv('DB_PORT', 3306))
