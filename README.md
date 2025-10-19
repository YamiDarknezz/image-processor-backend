# 🖼️ Backend de Procesamiento de Imágenes - Flask API

Backend completo para procesamiento de imágenes con Flask, basado en la aplicación PyQt5 original.

## 📋 Requisitos

- Python 3.8+
- pip
- virtualenv (recomendado)

## 🚀 Instalación

### 1. Crear entorno virtual

```bash
cd backend
python -m venv venv

# Activar entorno (Linux/Mac)
source venv/bin/activate

# Activar entorno (Windows)
venv\Scripts\activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar variables de entorno

El archivo `.env` ya está configurado con valores por defecto. Puedes modificarlo según necesites.

## ▶️ Ejecución

```bash
python run.py
```

El servidor se iniciará en `http://localhost:5000`

## 📡 Endpoints disponibles

### 1. Health Check

```
GET /api/health
```

### 2. Obtener filtros disponibles

```
GET /api/filters
```

### 3. Subir imagen

```
POST /api/upload
Content-Type: multipart/form-data

Body:
- image: archivo de imagen
```

### 4. Aplicar filtro simple

```
POST /api/apply-filter
Content-Type: application/json

Body:
{
  "filter_type": "promedio"
}
```

### 5. Aplicar filtro con parámetros

```
POST /api/apply-parametric
Content-Type: application/json

Body:
{
  "filter_type": "gaussiano",
  "params": {
    "size": 7
  }
}
```

### 6. Descargar imagen procesada

```
GET /api/download
```

### 7. Resetear procesador

```
POST /api/reset
```

## 🎨 Filtros disponibles

### Filtros Espaciales

- `promedio` - Filtro promedio 5x5
- `mediana` - Filtro mediana 5x5
- `gaussiano` - Filtro gaussiano (paramétrico: size)
- `bilateral` - Filtro bilateral (paramétrico: d, sigma)
- `minimo` - Filtro mínimo
- `maximo` - Filtro máximo
- `laplaciano` - Detector Laplaciano
- `sharpen` - Afilado
- `paso_bajo` - Filtro paso bajo

### Segmentación

- `umbral_global` - Umbralización global (paramétrico: threshold)
- `umbral_adaptativo` - Umbralización adaptativa
- `otsu` - Umbralización Otsu
- `binarizacion` - Binarización por rango (paramétrico: min, max)
- `canny` - Detector Canny (paramétrico: t1, t2)
- `hsv_segmentacion` - Segmentación HSV
- `bin_morfo` - Binarización + morfología

### Transformaciones

- `rotacion` - Rotación (paramétrico: angle)
- `escalado` - Escalado (paramétrico: scale)
- `traslacion` - Traslación (paramétrico: tx, ty)
- `volteo_h` - Volteo horizontal
- `volteo_v` - Volteo vertical
- `afin` - Transformación afín
- `perspectiva` - Transformación perspectiva
- `recorte` - Recorte central

### Morfología

- `erosion` - Erosión (paramétrico: iter)
- `dilatacion` - Dilatación (paramétrico: iter)
- `apertura` - Apertura (paramétrico: iter)
- `clausura` - Clausura (paramétrico: iter)
- `gradiente` - Gradiente morfológico (paramétrico: iter)
- `tophat` - Top Hat (paramétrico: iter)
- `blackhat` - Black Hat (paramétrico: iter)

### Color

- `grises` - Escala de grises
- `hsv` - Conversión a HSV
- `lab` - Conversión a LAB
- `canal_r` - Canal Rojo
- `canal_g` - Canal Verde
- `canal_b` - Canal Azul
- `canal_h` - Canal Hue
- `canal_s` - Canal Saturación
- `canal_v` - Canal Valor
- `colormap` - Mapa de color (paramétrico: colormap)

### Intensidad

- `inversion` - Inversión (negativo)
- `ecualizacion` - Ecualización de histograma
- `clahe` - CLAHE (paramétrico: clip)
- `gamma` - Corrección gamma (paramétrico: gamma)
- `logaritmo` - Transformación logarítmica
- `raiz` - Transformación raíz
- `brillo` - Ajuste de brillo (paramétrico: valor)
- `contraste` - Ajuste de contraste (paramétrico: valor)

### Efectos

- `lapiz` - Efecto lápiz
- `desenfoque_selectivo` - Desenfoque selectivo
- `comic` - Efecto cómic (paramétrico: levels)
- `caricatura` - Efecto caricatura
- `sepia` - Efecto sepia

## 📝 Ejemplos de uso con cURL

### Subir imagen

```bash
curl -X POST http://localhost:5000/api/upload \
  -F "image=@/path/to/image.jpg"
```

### Aplicar filtro simple

```bash
curl -X POST http://localhost:5000/api/apply-filter \
  -H "Content-Type: application/json" \
  -d '{"filter_type": "grises"}'
```

### Aplicar filtro paramétrico

```bash
curl -X POST http://localhost:5000/api/apply-parametric \
  -H "Content-Type: application/json" \
  -d '{
    "filter_type": "gaussiano",
    "params": {"size": 9}
  }'
```

### Descargar imagen

```bash
curl -X GET http://localhost:5000/api/download \
  --output imagen_procesada.png
```

## 🐛 Debugging

El servidor incluye manejo de errores detallado. Si algo falla, revisa:

1. Los logs en la consola donde ejecutaste `python run.py`
2. Los tracebacks completos se incluyen en las respuestas de error
3. Verifica que las carpetas `uploads/` y `temp/` existan

## 📁 Estructura del proyecto

```
backend/
├── app/
│   ├── __init__.py              # Inicialización Flask
│   ├── config.py                # Configuración
│   ├── routes/
│   │   ├── __init__.py
│   │   └── image_routes.py      # Endpoints API
│   ├── services/
│   │   ├── __init__.py
│   │   ├── image_processor.py   # Procesador principal
│   │   └── filters/             # Módulos de filtros
│   │       ├── spatial.py
│   │       ├── segmentation.py
│   │       ├── transformations.py
│   │       ├── morphology.py
│   │       ├── color.py
│   │       ├── intensity.py
│   │       └── effects.py
│   └── utils/
│       ├── validators.py        # Validaciones
│       └── helpers.py           # Funciones auxiliares
├── uploads/                     # Imágenes subidas
├── temp/                        # Imágenes procesadas
├── requirements.txt
├── run.py                       # Punto de entrada
└── .env                         # Variables de entorno
```

## 🔧 Configuración avanzada

### Cambiar puerto

En `run.py`, modifica:

```python
app.run(host='0.0.0.0', port=5000)
```

### Aumentar límite de tamaño de archivo

En `.env`:

```
MAX_CONTENT_LENGTH=33554432  # 32MB
```

### Permitir más formatos

En `.env`:

```
ALLOWED_EXTENSIONS=jpg,jpeg,png,bmp,tiff,webp
```

## 🚀 Deploy (Producción)

### Con Gunicorn

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Con Docker (próximamente)

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "run.py"]
```

## 📊 Testing

Puedes probar todos los endpoints con el script de prueba incluido (crear `test_api.py`).

## 🤝 Integración con Frontend

El backend está diseñado para trabajar con cualquier frontend (React, Vue, Angular, etc.). Las respuestas incluyen las imágenes en formato base64 para fácil visualización.

## ⚠️ Notas importantes

- Las imágenes se procesan en memoria y se guardan temporalmente
- El procesador mantiene solo una imagen a la vez
- Usa `/api/reset` para limpiar la memoria entre sesiones
- Los archivos temporales no se eliminan automáticamente

## 📄 Licencia

Mismo que el proyecto original PyQt5.
