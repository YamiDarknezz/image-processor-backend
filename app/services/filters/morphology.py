"""Filtros de morfología matemática"""
import cv2

def erosion(img, iterations=1):
    """Erosión morfológica"""
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    return cv2.erode(img, kernel, iterations=int(iterations))

def dilatacion(img, iterations=1):
    """Dilatación morfológica"""
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    return cv2.dilate(img, kernel, iterations=int(iterations))

def apertura(img, iterations=1):
    """Apertura morfológica (erosión + dilatación)"""
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    return cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel, iterations=int(iterations))

def clausura(img, iterations=1):
    """Clausura morfológica (dilatación + erosión)"""
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    return cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel, iterations=int(iterations))

def gradiente(img, iterations=1):
    """Gradiente morfológico"""
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    return cv2.morphologyEx(img, cv2.MORPH_GRADIENT, kernel, iterations=int(iterations))

def tophat(img, iterations=1):
    """Top Hat (resalta regiones más claras que el fondo)"""
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    return cv2.morphologyEx(img, cv2.MORPH_TOPHAT, kernel, iterations=int(iterations))

def blackhat(img, iterations=1):
    """Black Hat (resalta regiones más oscuras que el fondo)"""
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    return cv2.morphologyEx(img, cv2.MORPH_BLACKHAT, kernel, iterations=int(iterations))