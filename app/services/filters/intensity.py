"""Filtros de intensidad"""
import cv2
import numpy as np

def inversion(img):
    """Inversión de intensidad (negativo)"""
    return 255 - img

def ecualizacion(img):
    """Ecualización de histograma"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    equalized = cv2.equalizeHist(gray)
    return cv2.cvtColor(equalized, cv2.COLOR_GRAY2BGR)

def clahe(img, clip_limit=2.0):
    """CLAHE - Ecualización adaptativa con límite de contraste"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    clahe_obj = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=(8, 8))
    clahe_img = clahe_obj.apply(gray)
    return cv2.cvtColor(clahe_img, cv2.COLOR_GRAY2BGR)

def gamma(img, gamma_value=1.0):
    """Corrección gamma"""
    inv_gamma = 1.0 / gamma_value
    table = np.array([((i / 255.0) ** inv_gamma) * 255 for i in np.arange(0, 256)]).astype(np.uint8)
    return cv2.LUT(img, table)

def logaritmo(img):
    """Transformación logarítmica"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    c = 255 / (np.log(1 + np.max(gray)) + 1e-10)
    log_img = c * np.log(1 + gray.astype(np.float32))
    result = np.uint8(np.clip(log_img, 0, 255))
    return cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)

def raiz(img):
    """Transformación de raíz cuadrada"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    sqrt_img = 255 * np.sqrt(gray.astype(np.float32) / 255)
    result = np.uint8(sqrt_img)
    return cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)

def brillo(img, valor=50):
    """Ajuste de brillo"""
    return cv2.convertScaleAbs(img, alpha=1, beta=valor)

def contraste(img, valor=1.5):
    """Ajuste de contraste"""
    return cv2.convertScaleAbs(img, alpha=valor, beta=0)