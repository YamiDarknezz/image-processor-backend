"""Filtros de efectos artísticos"""
import cv2
import numpy as np

def lapiz(img):
    """Efecto lápiz de grafito"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    inv_gray = 255 - gray
    blurred = cv2.GaussianBlur(inv_gray, (21, 21), 0)
    result = cv2.divide(gray, 255 - blurred + 1)
    return cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)

def desenfoque_selectivo(img):
    """Desenfoque selectivo (bilateral)"""
    return cv2.bilateralFilter(img, 9, 75, 75)

def comic(img, levels=8):
    """Efecto cómic (posterización)"""
    posterize_levels = int(levels)
    result = (img // posterize_levels) * posterize_levels
    return result

def caricatura(img):
    """Efecto caricatura"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 100, 200)
    edges = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    bilateral = cv2.bilateralFilter(img, 9, 75, 75)
    return cv2.addWeighted(bilateral, 0.7, edges, 0.3, 0)

def sepia(img):
    """Efecto sepia (tonos cálidos vintage)"""
    kernel = np.array([[0.272, 0.534, 0.131],
                       [0.349, 0.686, 0.168],
                       [0.393, 0.769, 0.189]])
    result = cv2.transform(img, kernel)
    return np.clip(result, 0, 255).astype(np.uint8)