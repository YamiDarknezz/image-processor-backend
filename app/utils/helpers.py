"""Funciones auxiliares"""
import base64
import cv2
import numpy as np

def encode_image_to_base64(filepath):
    """Convertir imagen a base64"""
    try:
        with open(filepath, 'rb') as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
            return f"data:image/png;base64,{encoded_string}"
    except Exception as e:
        print(f"Error encoding image: {e}")
        return None

def decode_base64_to_image(base64_string):
    """Convertir base64 a imagen numpy"""
    try:
        # Remover el prefijo si existe
        if ',' in base64_string:
            base64_string = base64_string.split(',')[1]
        
        # Decodificar
        image_data = base64.b64decode(base64_string)
        nparr = np.frombuffer(image_data, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        return img
    except Exception as e:
        print(f"Error decoding image: {e}")
        return None

def get_colormap_from_string(colormap_name):
    """Obtener constante de colormap desde string"""
    colormaps = {
        'AUTUMN': cv2.COLORMAP_AUTUMN,
        'BONE': cv2.COLORMAP_BONE,
        'JET': cv2.COLORMAP_JET,
        'WINTER': cv2.COLORMAP_WINTER,
        'RAINBOW': cv2.COLORMAP_RAINBOW,
        'OCEAN': cv2.COLORMAP_OCEAN,
        'SUMMER': cv2.COLORMAP_SUMMER,
        'SPRING': cv2.COLORMAP_SPRING,
        'COOL': cv2.COLORMAP_COOL,
        'HSV': cv2.COLORMAP_HSV,
        'PINK': cv2.COLORMAP_PINK,
        'HOT': cv2.COLORMAP_HOT,
        'PARULA': cv2.COLORMAP_PARULA,
    }
    return colormaps.get(colormap_name.upper(), cv2.COLORMAP_JET)