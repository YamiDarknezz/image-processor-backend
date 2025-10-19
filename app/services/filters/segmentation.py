"""Filtros de segmentación"""
import cv2
import numpy as np

def umbral_global(img, threshold=127):
    """Umbralización global"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, int(threshold), 255, cv2.THRESH_BINARY)
    return cv2.cvtColor(binary, cv2.COLOR_GRAY2BGR)

def umbral_adaptativo(img):
    """Umbralización adaptativa"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    adaptive = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 11, 2
    )
    return cv2.cvtColor(adaptive, cv2.COLOR_GRAY2BGR)

def otsu(img):
    """Umbralización de Otsu"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return cv2.cvtColor(binary, cv2.COLOR_GRAY2BGR)

def binarizacion(img, min_val=50, max_val=150):
    """Binarización por rango"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    mask = cv2.inRange(gray, int(min_val), int(max_val))
    return cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)

def canny(img, t1=100, t2=200):
    """Detector de bordes Canny"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, int(t1), int(t2))
    return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

def hsv_segmentacion(img):
    """Segmentación HSV (ejemplo: detectar verde)"""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    lower_green = np.array([40, 40, 40])
    upper_green = np.array([80, 255, 255])
    mask = cv2.inRange(hsv, lower_green, upper_green)
    return cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)

def bin_morfo(img):
    """Binarización + operación morfológica"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    result = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)
    return cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)