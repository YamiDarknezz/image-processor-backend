from flask import request, jsonify, send_file, current_app
from werkzeug.utils import secure_filename
from . import image_bp
from ..services.image_processor import ImageProcessor
from ..utils.validators import allowed_file, validate_filter_params
from ..utils.helpers import encode_image_to_base64, decode_base64_to_image
import os
import traceback

processor = ImageProcessor()

@image_bp.route('/health', methods=['GET'])
def health_check():
    """Verificar que el servidor está funcionando"""
    return jsonify({
        'status': 'ok',
        'message': 'Image Processing API está funcionando correctamente'
    })

@image_bp.route('/filters', methods=['GET'])
def get_available_filters():
    """Obtener lista de filtros disponibles"""
    return jsonify({
        'filters': {
            'spatial': [
                'promedio', 'mediana', 'gaussiano', 'bilateral',
                'minimo', 'maximo', 'laplaciano', 'sharpen', 'paso_bajo'
            ],
            'segmentation': [
                'umbral_global', 'umbral_adaptativo', 'otsu',
                'binarizacion', 'canny', 'hsv_segmentacion', 'bin_morfo'
            ],
            'transformations': [
                'rotacion', 'escalado', 'traslacion', 'volteo_h',
                'volteo_v', 'afin', 'perspectiva', 'recorte'
            ],
            'morphology': [
                'erosion', 'dilatacion', 'apertura', 'clausura',
                'gradiente', 'tophat', 'blackhat'
            ],
            'color': [
                'grises', 'hsv', 'lab', 'canal_r', 'canal_g',
                'canal_b', 'canal_h', 'canal_s', 'canal_v', 'colormap'
            ],
            'intensity': [
                'inversion', 'ecualizacion', 'clahe', 'gamma',
                'logaritmo', 'raiz', 'brillo', 'contraste'
            ],
            'effects': [
                'lapiz', 'desenfoque_selectivo', 'comic',
                'caricatura', 'sepia'
            ]
        },
        'parametric_filters': [
            'gaussiano', 'bilateral', 'rotacion', 'escalado',
            'traslacion', 'erosion', 'dilatacion', 'apertura',
            'clausura', 'gradiente', 'tophat', 'blackhat',
            'umbral_global', 'binarizacion', 'canny', 'brillo',
            'contraste', 'gamma', 'clahe', 'colormap', 'comic'
        ]
    })

@image_bp.route('/upload', methods=['POST'])
def upload_image():
    """Subir una imagen"""
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No se proporcionó ninguna imagen'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No se seleccionó ningún archivo'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Formato de archivo no permitido'}), 400
        
        # Guardar imagen original
        filename = secure_filename(file.filename)
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Cargar imagen en el procesador
        success = processor.load_image(filepath)
        
        if not success:
            return jsonify({'error': 'No se pudo cargar la imagen'}), 400
        
        # Convertir a base64 para enviar al frontend
        image_base64 = encode_image_to_base64(filepath)
        
        return jsonify({
            'message': 'Imagen cargada correctamente',
            'filename': filename,
            'image': image_base64
        })
    
    except Exception as e:
        return jsonify({
            'error': f'Error al cargar imagen: {str(e)}',
            'traceback': traceback.format_exc()
        }), 500

@image_bp.route('/apply-filter', methods=['POST'])
def apply_filter():
    """Aplicar filtro simple (sin parámetros)"""
    try:
        data = request.get_json()
        
        if not data or 'filter_type' not in data:
            return jsonify({'error': 'No se especificó el tipo de filtro'}), 400
        
        filter_type = data['filter_type']
        
        # Aplicar filtro
        result = processor.apply_filter(filter_type)
        
        if result is None:
            return jsonify({'error': 'Error al aplicar el filtro'}), 500
        
        # Guardar resultado temporal
        temp_path = os.path.join(current_app.config['TEMP_FOLDER'], 'processed.png')
        processor.save_processed_image(temp_path)
        
        # Convertir a base64
        image_base64 = encode_image_to_base64(temp_path)
        
        return jsonify({
            'message': 'Filtro aplicado correctamente',
            'filter': filter_type,
            'image': image_base64
        })
    
    except Exception as e:
        return jsonify({
            'error': f'Error al aplicar filtro: {str(e)}',
            'traceback': traceback.format_exc()
        }), 500

@image_bp.route('/apply-parametric', methods=['POST'])
def apply_parametric_filter():
    """Aplicar filtro con parámetros"""
    try:
        data = request.get_json()
        
        if not data or 'filter_type' not in data or 'params' not in data:
            return jsonify({'error': 'Faltan datos requeridos (filter_type, params)'}), 400
        
        filter_type = data['filter_type']
        params = data['params']
        
        # Validar parámetros
        validation_error = validate_filter_params(filter_type, params)
        if validation_error:
            return jsonify({'error': validation_error}), 400
        
        # Aplicar filtro
        result = processor.apply_parametric_filter(filter_type, params)
        
        if result is None:
            return jsonify({'error': 'Error al aplicar el filtro'}), 500
        
        # Guardar resultado temporal
        temp_path = os.path.join(current_app.config['TEMP_FOLDER'], 'processed.png')
        processor.save_processed_image(temp_path)
        
        # Convertir a base64
        image_base64 = encode_image_to_base64(temp_path)
        
        return jsonify({
            'message': 'Filtro aplicado correctamente',
            'filter': filter_type,
            'params': params,
            'image': image_base64
        })
    
    except Exception as e:
        return jsonify({
            'error': f'Error al aplicar filtro: {str(e)}',
            'traceback': traceback.format_exc()
        }), 500

@image_bp.route('/download', methods=['GET'])
def download_processed():
    """Descargar imagen procesada"""
    try:
        temp_path = os.path.join(current_app.config['TEMP_FOLDER'], 'processed.png')
        
        if not os.path.exists(temp_path):
            return jsonify({'error': 'No hay imagen procesada disponible'}), 404
        
        return send_file(
            temp_path,
            mimetype='image/png',
            as_attachment=True,
            download_name='imagen_procesada.png'
        )
    
    except Exception as e:
        return jsonify({'error': f'Error al descargar: {str(e)}'}), 500

@image_bp.route('/reset', methods=['POST'])
def reset_processor():
    """Resetear el procesador (limpiar imágenes)"""
    try:
        processor.reset()
        return jsonify({'message': 'Procesador limpiado correctamente'})
    
    except Exception as e:
        return jsonify({'error': f'Error al limpiar: {str(e)}'}), 500