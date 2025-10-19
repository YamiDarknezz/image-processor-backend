"""Filtros de espacios de color"""
import cv2

def grises(img):
    """Convertir a escala de grises"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

def hsv(img):
    """Convertir a espacio HSV"""
    return cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

def lab(img):
    """Convertir a espacio LAB"""
    return cv2.cvtColor(img, cv2.COLOR_BGR2LAB)

def canal_r(img):
    """Extraer canal Rojo"""
    r = img[:, :, 2]
    return cv2.cvtColor(r, cv2.COLOR_GRAY2BGR)

def canal_g(img):
    """Extraer canal Verde"""
    g = img[:, :, 1]
    return cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)

def canal_b(img):
    """Extraer canal Azul"""
    b = img[:, :, 0]
    return cv2.cvtColor(b, cv2.COLOR_GRAY2BGR)

def canal_h(img):
    """Extraer canal Hue (Matiz)"""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h = hsv[:, :, 0]
    return cv2.cvtColor(h, cv2.COLOR_GRAY2BGR)

def canal_s(img):
    """Extraer canal Saturación"""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    s = hsv[:, :, 1]
    return cv2.cvtColor(s, cv2.COLOR_GRAY2BGR)

def canal_v(img):
    """Extraer canal Valor (Brillo)"""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    v = hsv[:, :, 2]
    return cv2.cvtColor(v, cv2.COLOR_GRAY2BGR)

def colormap(img, colormap_type=cv2.COLORMAP_JET):
    """Aplicar mapa de color"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return cv2.applyColorMap(gray, colormap_type)