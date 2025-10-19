"""Validadores de datos"""
from flask import current_app
import cv2

def allowed_file(filename):
    """Verificar si la extensión del archivo es permitida"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']

def validate_filter_params(filter_type, params):
    """Validar parámetros de filtros"""
    
    # Definir rangos válidos para cada parámetro
    param_ranges = {
        'gaussiano': {
            'size': (1, 31)
        },
        'bilateral': {
            'd': (5, 25),
            'sigma': (10, 200)
        },
        'rotacion': {
            'angle': (-180, 180)
        },
        'escalado': {
            'scale': (0.1, 3.0)
        },
        'traslacion': {
            'tx': (-200, 200),
            'ty': (-200, 200)
        },
        'erosion': {
            'iter': (1, 10)
        },
        'dilatacion': {
            'iter': (1, 10)
        },
        'apertura': {
            'iter': (1, 10)
        },
        'clausura': {
            'iter': (1, 10)
        },
        'gradiente': {
            'iter': (1, 10)
        },
        'tophat': {
            'iter': (1, 10)
        },
        'blackhat': {
            'iter': (1, 10)
        },
        'umbral_global': {
            'threshold': (0, 255)
        },
        'binarizacion': {
            'min': (0, 255),
            'max': (0, 255)
        },
        'canny': {
            't1': (0, 255),
            't2': (50, 500)
        },
        'brillo': {
            'valor': (-100, 100)
        },
        'contraste': {
            'valor': (0.5, 3.0)
        },
        'gamma': {
            'gamma': (0.5, 3.0)
        },
        'clahe': {
            'clip': (1.0, 5.0)
        },
        'comic': {
            'levels': (2, 32)
        },
        'colormap': {
            'colormap': None  # Validación especial
        }
    }
    
    if filter_type not in param_ranges:
        return f"Tipo de filtro '{filter_type}' no reconocido"
    
    ranges = param_ranges[filter_type]
    
    # Validar colormap especialmente
    if filter_type == 'colormap':
        valid_colormaps = [
            cv2.COLORMAP_AUTUMN, cv2.COLORMAP_BONE, cv2.COLORMAP_JET,
            cv2.COLORMAP_WINTER, cv2.COLORMAP_RAINBOW, cv2.COLORMAP_OCEAN,
            cv2.COLORMAP_SUMMER, cv2.COLORMAP_SPRING, cv2.COLORMAP_COOL,
            cv2.COLORMAP_HSV, cv2.COLORMAP_PINK, cv2.COLORMAP_HOT,
            cv2.COLORMAP_PARULA
        ]
        if 'colormap' not in params or params['colormap'] not in valid_colormaps:
            return "Colormap inválido"
        return None
    
    # Validar cada parámetro
    for param_name, (min_val, max_val) in ranges.items():
        if param_name not in params:
            return f"Falta el parámetro '{param_name}'"
        
        value = params[param_name]
        
        # Validar tipo
        if not isinstance(value, (int, float)):
            return f"El parámetro '{param_name}' debe ser numérico"
        
        # Validar rango
        if not (min_val <= value <= max_val):
            return f"El parámetro '{param_name}' debe estar entre {min_val} y {max_val}"
    
    return None