import cv2
import numpy as np
from .filters import spatial, segmentation, transformations, morphology, color, intensity, effects

class ImageProcessor:
    def __init__(self):
        self.original_image = None
        self.processed_image = None
    
    def load_image(self, filepath):
        """Cargar imagen desde archivo"""
        try:
            self.original_image = cv2.imread(filepath)
            return self.original_image is not None
        except Exception as e:
            print(f"Error cargando imagen: {e}")
            return False
    
    def apply_filter(self, filter_type):
        """Aplicar filtro simple (sin parámetros)"""
        if self.original_image is None:
            return None
        
        try:
            img = self.original_image.copy()
            
            # Filtros espaciales
            if filter_type == 'promedio':
                result = spatial.promedio(img)
            elif filter_type == 'mediana':
                result = spatial.mediana(img)
            elif filter_type == 'minimo':
                result = spatial.minimo(img)
            elif filter_type == 'maximo':
                result = spatial.maximo(img)
            elif filter_type == 'laplaciano':
                result = spatial.laplaciano(img)
            elif filter_type == 'sharpen':
                result = spatial.sharpen(img)
            elif filter_type == 'paso_bajo':
                result = spatial.paso_bajo(img)
            
            # Segmentación
            elif filter_type == 'umbral_adaptativo':
                result = segmentation.umbral_adaptativo(img)
            elif filter_type == 'otsu':
                result = segmentation.otsu(img)
            elif filter_type == 'hsv_segmentacion':
                result = segmentation.hsv_segmentacion(img)
            elif filter_type == 'bin_morfo':
                result = segmentation.bin_morfo(img)
            
            # Transformaciones
            elif filter_type == 'volteo_h':
                result = transformations.volteo_h(img)
            elif filter_type == 'volteo_v':
                result = transformations.volteo_v(img)
            elif filter_type == 'afin':
                result = transformations.afin(img)
            elif filter_type == 'perspectiva':
                result = transformations.perspectiva(img)
            elif filter_type == 'recorte':
                result = transformations.recorte(img)
            
            # Color
            elif filter_type == 'grises':
                result = color.grises(img)
            elif filter_type == 'hsv':
                result = color.hsv(img)
            elif filter_type == 'lab':
                result = color.lab(img)
            elif filter_type == 'canal_r':
                result = color.canal_r(img)
            elif filter_type == 'canal_g':
                result = color.canal_g(img)
            elif filter_type == 'canal_b':
                result = color.canal_b(img)
            elif filter_type == 'canal_h':
                result = color.canal_h(img)
            elif filter_type == 'canal_s':
                result = color.canal_s(img)
            elif filter_type == 'canal_v':
                result = color.canal_v(img)
            
            # Intensidad
            elif filter_type == 'inversion':
                result = intensity.inversion(img)
            elif filter_type == 'ecualizacion':
                result = intensity.ecualizacion(img)
            elif filter_type == 'logaritmo':
                result = intensity.logaritmo(img)
            elif filter_type == 'raiz':
                result = intensity.raiz(img)
            
            # Efectos
            elif filter_type == 'lapiz':
                result = effects.lapiz(img)
            elif filter_type == 'desenfoque_selectivo':
                result = effects.desenfoque_selectivo(img)
            elif filter_type == 'caricatura':
                result = effects.caricatura(img)
            elif filter_type == 'sepia':
                result = effects.sepia(img)
            
            else:
                return None
            
            self.processed_image = result
            return result
        
        except Exception as e:
            print(f"Error aplicando filtro {filter_type}: {e}")
            return None
    
    def apply_parametric_filter(self, filter_type, params):
        """Aplicar filtro con parámetros"""
        if self.original_image is None:
            return None
        
        try:
            img = self.original_image.copy()
            
            # Filtros espaciales paramétricos
            if filter_type == 'gaussiano':
                result = spatial.gaussiano(img, params.get('size', 5))
            elif filter_type == 'bilateral':
                result = spatial.bilateral(img, params.get('d', 9), params.get('sigma', 75))
            
            # Segmentación paramétrica
            elif filter_type == 'umbral_global':
                result = segmentation.umbral_global(img, params.get('threshold', 127))
            elif filter_type == 'binarizacion':
                result = segmentation.binarizacion(img, params.get('min', 50), params.get('max', 150))
            elif filter_type == 'canny':
                result = segmentation.canny(img, params.get('t1', 100), params.get('t2', 200))
            
            # Transformaciones paramétricas
            elif filter_type == 'rotacion':
                result = transformations.rotacion(img, params.get('angle', 45))
            elif filter_type == 'escalado':
                result = transformations.escalado(img, params.get('scale', 1.5))
            elif filter_type == 'traslacion':
                result = transformations.traslacion(img, params.get('tx', 50), params.get('ty', 50))
            
            # Morfología paramétrica
            elif filter_type == 'erosion':
                result = morphology.erosion(img, params.get('iter', 1))
            elif filter_type == 'dilatacion':
                result = morphology.dilatacion(img, params.get('iter', 1))
            elif filter_type == 'apertura':
                result = morphology.apertura(img, params.get('iter', 1))
            elif filter_type == 'clausura':
                result = morphology.clausura(img, params.get('iter', 1))
            elif filter_type == 'gradiente':
                result = morphology.gradiente(img, params.get('iter', 1))
            elif filter_type == 'tophat':
                result = morphology.tophat(img, params.get('iter', 1))
            elif filter_type == 'blackhat':
                result = morphology.blackhat(img, params.get('iter', 1))
            
            # Intensidad paramétrica
            elif filter_type == 'brillo':
                result = intensity.brillo(img, params.get('valor', 50))
            elif filter_type == 'contraste':
                result = intensity.contraste(img, params.get('valor', 1.5))
            elif filter_type == 'gamma':
                result = intensity.gamma(img, params.get('gamma', 1.0))
            elif filter_type == 'clahe':
                result = intensity.clahe(img, params.get('clip', 2.0))
            
            # Color paramétrico
            elif filter_type == 'colormap':
                result = color.colormap(img, params.get('colormap', cv2.COLORMAP_JET))
            
            # Efectos paramétricos
            elif filter_type == 'comic':
                result = effects.comic(img, params.get('levels', 8))
            
            else:
                return None
            
            self.processed_image = result
            return result
        
        except Exception as e:
            print(f"Error aplicando filtro paramétrico {filter_type}: {e}")
            return None
    
    def save_processed_image(self, filepath):
        """Guardar imagen procesada"""
        if self.processed_image is None:
            return False
        
        try:
            cv2.imwrite(filepath, self.processed_image)
            return True
        except Exception as e:
            print(f"Error guardando imagen: {e}")
            return False
    
    def reset(self):
        """Limpiar imágenes"""
        self.original_image = None
        self.processed_image = None