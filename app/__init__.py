from flask import Flask
from flask_cors import CORS
from .config import Config
import os

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # CORS
    CORS(app, resources={
        r"/api/*": {
            "origins": "*",
            "methods": ["GET", "POST", "OPTIONS"],
            "allow_headers": ["Content-Type"]
        }
    })
    
    # ✅ Convertir rutas relativas en absolutas
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, '..', app.config['UPLOAD_FOLDER'])
    app.config['TEMP_FOLDER'] = os.path.join(BASE_DIR, '..', app.config['TEMP_FOLDER'])
    
    # Crear carpetas necesarias
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['TEMP_FOLDER'], exist_ok=True)
    
    # Registrar blueprints
    from .routes import image_bp
    app.register_blueprint(image_bp, url_prefix='/api')
    
    # Manejo de errores
    @app.errorhandler(404)
    def not_found(error):
        return {'error': 'Endpoint no encontrado'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return {'error': 'Error interno del servidor'}, 500
    
    @app.errorhandler(413)
    def too_large(error):
        return {'error': 'Archivo demasiado grande'}, 413
    
    return app