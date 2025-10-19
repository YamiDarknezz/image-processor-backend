# 🚀 Guía de Inicio Rápido

## ⚡ Instalación Rápida (5 minutos)

### 1️⃣ Requisitos Previos

```bash
# Verificar Python
python --version  # Debe ser 3.8 o superior

# Verificar pip
pip --version
```

### 2️⃣ Clonar/Crear Estructura

```bash
# Crear carpeta del proyecto
mkdir image-processor-backend
cd image-processor-backend

# Crear estructura de carpetas
mkdir -p app/routes app/services/filters app/utils uploads temp
```

### 3️⃣ Crear Entorno Virtual

```bash
# Linux/Mac
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 4️⃣ Instalar Dependencias

```bash
# Copiar el archivo requirements.txt y ejecutar:
pip install -r requirements.txt
```

### 5️⃣ Verificar Instalación

```bash
pip list
```

Debes ver:

- Flask
- flask-cors
- opencv-python
- numpy
- python-dotenv
- Pillow
- werkzeug

### 6️⃣ Ejecutar el Servidor

```bash
python run.py
```

Deberías ver:

```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

### 7️⃣ Probar la API

Abre otra terminal y ejecuta:

```bash
curl http://localhost:5000/api/health
```

Respuesta esperada:

```json
{
  "status": "ok",
  "message": "Image Processing API está funcionando correctamente"
}
```

## 🧪 Probar con el Cliente HTML

1. Abre `test_client.html` en tu navegador
2. Haz clic en "📁 Cargar Imagen"
3. Selecciona una imagen
4. Prueba diferentes filtros
5. Descarga el resultado

## 🔧 Solución de Problemas Comunes

### Error: "No module named 'cv2'"

```bash
pip install opencv-python
```

### Error: "Port 5000 is already in use"

Cambia el puerto en `run.py`:

```python
app.run(host='0.0.0.0', port=5001)
```

### Error: "CORS policy"

Verifica que el backend esté corriendo y que uses `http://localhost:5000` (no `127.0.0.1`)

### Error al cargar imagen grande

Aumenta el límite en `.env`:

```
MAX_CONTENT_LENGTH=33554432
```

### Imagen no se procesa

Verifica que las carpetas `uploads/` y `temp/` existan y tengan permisos de escritura:

```bash
mkdir -p uploads temp
chmod 755 uploads temp
```

## 📋 Checklist de Archivos

Asegúrate de tener todos estos archivos:

```
✅ run.py
✅ requirements.txt
✅ .env
✅ .gitignore
✅ app/__init__.py
✅ app/config.py
✅ app/routes/__init__.py
✅ app/routes/image_routes.py
✅ app/services/__init__.py
✅ app/services/image_processor.py
✅ app/services/filters/__init__.py
✅ app/services/filters/spatial.py
✅ app/services/filters/segmentation.py
✅ app/services/filters/transformations.py
✅ app/services/filters/morphology.py
✅ app/services/filters/color.py
✅ app/services/filters/intensity.py
✅ app/services/filters/effects.py
✅ app/utils/__init__.py
✅ app/utils/validators.py
✅ app/utils/helpers.py
✅ uploads/.gitkeep
✅ temp/.gitkeep
```

## 🎯 Primeros Pasos

### Ejemplo 1: Subir y Procesar con Python

```python
import requests

# Subir imagen
with open('foto.jpg', 'rb') as f:
    files = {'image': f}
    response = requests.post('http://localhost:5000/api/upload', files=files)
    print(response.json())

# Aplicar filtro
data = {'filter_type': 'grises'}
response = requests.post(
    'http://localhost:5000/api/apply-filter',
    json=data
)
print(response.json())
```

### Ejemplo 2: Script de Prueba

```bash
# Ejecutar script de prueba incluido
python test_api.py imagen.jpg
```

### Ejemplo 3: Cliente Web

```bash
# Abrir cliente HTML
# Linux/Mac
open test_client.html

# Windows
start test_client.html
```

## 🐳 Docker (Opcional)

### Crear Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Crear carpetas
RUN mkdir -p uploads temp

EXPOSE 5000

CMD ["python", "run.py"]
```

### Construir y Ejecutar

```bash
# Construir imagen
docker build -t image-processor .

# Ejecutar contenedor
docker run -p 5000:5000 image-processor
```

## 📊 Comandos Útiles

```bash
# Ver logs en tiempo real
tail -f app.log

# Limpiar archivos temporales
rm -rf temp/* uploads/*

# Reinstalar dependencias
pip install -r requirements.txt --force-reinstall

# Actualizar pip
pip install --upgrade pip

# Listar rutas disponibles
curl http://localhost:5000/api/filters | python -m json.tool
```

## 🔐 Variables de Entorno

Crea o edita `.env`:

```env
FLASK_APP=run.py
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=cambia-esto-en-produccion
UPLOAD_FOLDER=uploads
TEMP_FOLDER=temp
MAX_CONTENT_LENGTH=16777216
ALLOWED_EXTENSIONS=jpg,jpeg,png,bmp,tiff
```

## 🎓 Siguientes Pasos

1. ✅ **Backend Funcionando** - Ya lo tienes!
2. 🎨 **Crear Frontend** - Usa React, Vue o Angular
3. 🔒 **Agregar Autenticación** - JWT o OAuth
4. 📦 **Deploy** - Heroku, AWS, DigitalOcean
5. 🚀 **Optimizar** - Redis cache, CDN, etc.

## 📚 Recursos

- [Flask Documentation](https://flask.palletsprojects.com/)
- [OpenCV Python Tutorials](https://docs.opencv.org/master/d6/d00/tutorial_py_root.html)
- [REST API Best Practices](https://restfulapi.net/)

## 💡 Tips

- Usa **Postman** o **Insomnia** para probar endpoints
- Activa el **debug mode** durante desarrollo
- Lee los **logs** cuando algo falle
- Prueba con **imágenes pequeñas** primero
- Mantén las **dependencias actualizadas**

## 🆘 Necesitas Ayuda?

1. Revisa los logs en la consola
2. Verifica que todas las dependencias estén instaladas
3. Asegúrate de que el puerto 5000 esté libre
4. Prueba con el script `test_api.py`
5. Revisa los ejemplos en `FRONTEND_INTEGRATION.md`

---

**¡Listo! Tu backend está funcionando. Ahora puedes crear un frontend increíble! 🎉**
