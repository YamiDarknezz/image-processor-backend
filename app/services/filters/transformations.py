"""Filtros de transformaciones geométricas"""
import cv2
import numpy as np

def rotacion(img, angle=45):
    """Rotación de imagen"""
    h, w = img.shape[:2]
    center = (w // 2, h // 2)
    matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
    return cv2.warpAffine(img, matrix, (w, h))

def escalado(img, scale=1.5):
    """Escalado de imagen"""
    return cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)

def traslacion(img, tx=50, ty=50):
    """Traslación de imagen"""
    matrix = np.float32([[1, 0, int(tx)], [0, 1, int(ty)]])
    h, w = img.shape[:2]
    return cv2.warpAffine(img, matrix, (w, h))

def volteo_h(img):
    """Volteo horizontal (espejo)"""
    return cv2.flip(img, 1)

def volteo_v(img):
    """Volteo vertical"""
    return cv2.flip(img, 0)

def afin(img):
    """Transformación afín"""
    h, w = img.shape[:2]
    pts1 = np.float32([[0, 0], [w, 0], [0, h]])
    pts2 = np.float32([[w*0.1, h*0.1], [w*0.9, h*0.1], [0, h]])
    matrix = cv2.getAffineTransform(pts1, pts2)
    return cv2.warpAffine(img, matrix, (w, h))

def perspectiva(img):
    """Transformación de perspectiva"""
    h, w = img.shape[:2]
    pts1 = np.float32([[0, 0], [w, 0], [0, h], [w, h]])
    pts2 = np.float32([[w*0.1, h*0.1], [w*0.9, 0], [0, h], [w*0.9, h*0.9]])
    matrix = cv2.getPerspectiveTransform(pts1, pts2)
    return cv2.warpPerspective(img, matrix, (w, h))

def recorte(img):
    """Recortar imagen (centro 50%)"""
    h, w = img.shape[:2]
    return img[h//4:3*h//4, w//4:3*w//4]