"""Filtros espaciales"""
import cv2
import numpy as np

def promedio(img):
    """Filtro promedio 5x5"""
    return cv2.blur(img, (5, 5))

def mediana(img):
    """Filtro mediana 5x5"""
    return cv2.medianBlur(img, 5)

def gaussiano(img, size=5):
    """Filtro gaussiano con tamaño configurable"""
    size = int(size)
    if size % 2 == 0:
        size += 1
    return cv2.GaussianBlur(img, (size, size), 0)

def bilateral(img, d=9, sigma=75):
    """Filtro bilateral"""
    return cv2.bilateralFilter(img, int(d), sigma, sigma)

def minimo(img):
    """Filtro mínimo (erosión)"""
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    return cv2.erode(img, kernel)

def maximo(img):
    """Filtro máximo (dilatación)"""
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    return cv2.dilate(img, kernel)

def laplaciano(img):
    """Detector de bordes Laplaciano"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    laplacian = cv2.Laplacian(gray, cv2.CV_8U)
    return cv2.cvtColor(laplacian, cv2.COLOR_GRAY2BGR)

def sharpen(img):
    """Filtro de afilado"""
    kernel = np.array([[-1, -1, -1], [-1, 9, -1], [-1, -1, -1]])
    return cv2.filter2D(img, -1, kernel)

def paso_bajo(img):
    """Filtro paso bajo (Gaussiano 9x9)"""
    return cv2.GaussianBlur(img, (9, 9), 0)