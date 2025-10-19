# 🎯 Ejemplos Avanzados de Uso

## 📝 Tabla de Contenidos

1. [Batch Processing](#batch-processing)
2. [Pipeline de Filtros](#pipeline-de-filtros)
3. [Comparación de Resultados](#comparación-de-resultados)
4. [Integración con ML](#integración-con-ml)
5. [Procesamiento Asíncrono](#procesamiento-asíncrono)
6. [Custom Filters](#custom-filters)

---

## 1. 🔄 Batch Processing

Procesar múltiples imágenes con el mismo filtro:

```python
import requests
import os
from pathlib import Path

API_URL = "http://localhost:5000/api"

def batch_process(image_folder, filter_type, params=None, output_folder="output"):
    """Procesar todas las imágenes en una carpeta"""

    # Crear carpeta de salida
    Path(output_folder).mkdir(exist_ok=True)

    # Obtener todas las imágenes
    images = [f for f in os.listdir(image_folder)
              if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]

    results = []

    for img_name in images:
        print(f"📸 Procesando: {img_name}")
        img_path = os.path.join(image_folder, img_name)

        # 1. Subir imagen
        with open(img_path, 'rb') as f:
            files = {'image': f}
            upload_response = requests.post(f"{API_URL}/upload", files=files)

        if upload_response.status_code != 200:
            print(f"❌ Error subiendo {img_name}")
            continue

        # 2. Aplicar filtro
        if params:
            filter_response = requests.post(
                f"{API_URL}/apply-parametric",
                json={'filter_type': filter_type, 'params': params}
            )
        else:
            filter_response = requests.post(
                f"{API_URL}/apply-filter",
                json={'filter_type': filter_type}
            )

        if filter_response.status_code != 200:
            print(f"❌ Error procesando {img_name}")
            continue

        # 3. Descargar resultado
        download_response = requests.get(f"{API_URL}/download")

        if download_response.status_code == 200:
            output_path = os.path.join(output_folder, f"processed_{img_name}")
            with open(output_path, 'wb') as f:
                f.write(download_response.content)

            results.append({
                'original': img_name,
                'processed': output_path,
                'success': True
            })
            print(f"✅ Guardado: {output_path}")

        # 4. Reset para siguiente imagen
        requests.post(f"{API_URL}/reset")

    return results

# Ejemplo de uso
if __name__ == "__main__":
    results = batch_process(
        image_folder="imagenes",
        filter_type="gaussiano",
        params={'size': 9},
        output_folder="resultados"
    )

    print(f"\n✅ Procesadas {len(results)} imágenes")
```

---

## 2. 🔗 Pipeline de Filtros

Aplicar múltiples filtros en secuencia:

```python
def apply_filter_pipeline(image_path, filters_config):
    """
    Aplicar múltiples filtros en secuencia

    filters_config: lista de tuplas (filter_type, params)
    Ejemplo: [
        ('grises', None),
        ('gaussiano', {'size': 5}),
        ('canny', {'t1': 100, 't2': 200})
    ]
    """

    # 1. Subir imagen inicial
    with open(image_path, 'rb') as f:
        files = {'image': f}
        response = requests.post(f"{API_URL}/upload", files=files)

    if response.status_code != 200:
        raise Exception("Error subiendo imagen")

    # 2. Aplicar filtros secuencialmente
    results = []

    for i, (filter_type, params) in enumerate(filters_config):
        print(f"Paso {i+1}/{len(filters_config)}: Aplicando {filter_type}")

        if params:
            response = requests.post(
                f"{API_URL}/apply-parametric",
                json={'filter_type': filter_type, 'params': params}
            )
        else:
            response = requests.post(
                f"{API_URL}/apply-filter",
                json={'filter_type': filter_type}
            )

        if response.status_code == 200:
            data = response.json()
            results.append({
                'step': i+1,
                'filter': filter_type,
                'params': params,
                'image': data['image']
            })

            # Para el siguiente filtro, la imagen procesada se convierte en la "original"
            # Esto ya lo hace automáticamente el backend
        else:
            print(f"❌ Error en paso {i+1}")
            break

    return results

# Ejemplo: Pipeline de detección de bordes
pipeline = [
    ('grises', None),                    # Convertir a escala de grises
    ('gaussiano', {'size': 5}),          # Reducir ruido
    ('canny', {'t1': 100, 't2': 200}),   # Detectar bordes
]

results = apply_filter_pipeline("foto.jpg", pipeline)

# Guardar resultado final
download_response = requests.get(f"{API_URL}/download")
with open("resultado_pipeline.png", 'wb') as f:
    f.write(download_response.content)
```

---

## 3. 📊 Comparación de Resultados

Comparar diferentes filtros sobre la misma imagen:

```python
import matplotlib.pyplot as plt
import base64
from io import BytesIO
from PIL import Image

def compare_filters(image_path, filters_to_compare):
    """
    Comparar múltiples filtros en una grid
    """

    # Subir imagen
    with open(image_path, 'rb') as f:
        files = {'image': f}
        upload_response = requests.post(f"{API_URL}/upload", files=files)

    original_b64 = upload_response.json()['image']

    # Aplicar cada filtro y guardar resultados
    results = {'Original': original_b64}

    for filter_name, filter_config in filters_to_compare.items():
        filter_type = filter_config.get('type')
        params = filter_config.get('params')

        if params:
            response = requests.post(
                f"{API_URL}/apply-parametric",
                json={'filter_type': filter_type, 'params': params}
            )
        else:
            response = requests.post(
                f"{API_URL}/apply-filter",
                json={'filter_type': filter_type}
            )

        if response.status_code == 200:
            results[filter_name] = response.json()['image']

        # Re-subir original para siguiente filtro
        with open(image_path, 'rb') as f:
            files = {'image': f}
            requests.post(f"{API_URL}/upload", files=files)

    # Visualizar en grid
    n_filters = len(results)
    cols = 3
    rows = (n_filters + cols - 1) // cols

    fig, axes = plt.subplots(rows, cols, figsize=(15, 5*rows))
    axes = axes.flatten() if n_filters > 1 else [axes]

    for idx, (name, img_b64) in enumerate(results.items()):
        # Decodificar base64
        img_data = base64.b64decode(img_b64.split(',')[1])
        img = Image.open(BytesIO(img_data))

        axes[idx].imshow(img)
        axes[idx].set_title(name, fontsize=12, fontweight='bold')
        axes[idx].axis('off')

    # Ocultar ejes extra
    for idx in range(n_filters, len(axes)):
        axes[idx].axis('off')

    plt.tight_layout()
    plt.savefig('comparison.png', dpi=150, bbox_inches='tight')
    plt.show()

    print("✅ Comparación guardada en: comparison.png")

# Ejemplo de uso
filters_comparison = {
    'Gaussiano 5x5': {'type': 'gaussiano', 'params': {'size': 5}},
    'Gaussiano 15x15': {'type': 'gaussiano', 'params': {'size': 15}},
    'Mediana': {'type': 'mediana'},
    'Bilateral': {'type': 'bilateral', 'params': {'d': 9, 'sigma': 75}},
    'Sharpen': {'type': 'sharpen'},
    'Laplaciano': {'type': 'laplaciano'},
}

compare_filters("foto.jpg", filters_comparison)
```

---

## 4. 🤖 Integración con ML

Usar filtros como preprocesamiento para ML:

```python
import numpy as np
from sklearn.cluster import KMeans

def preprocess_for_ml(image_path, filter_pipeline):
    """Preprocesar imagen para machine learning"""

    # Aplicar pipeline de filtros
    results = apply_filter_pipeline(image_path, filter_pipeline)

    # Obtener imagen procesada final
    final_image_b64 = results[-1]['image']

    # Convertir a numpy array
    img_data = base64.b64decode(final_image_b64.split(',')[1])
    img = Image.open(BytesIO(img_data))
    img_array = np.array(img)

    return img_array

def segment_with_kmeans(image_path, n_clusters=3):
    """Segmentar imagen usando K-Means después de preprocesamiento"""

    # Pipeline de preprocesamiento
    pipeline = [
        ('grises', None),
        ('gaussiano', {'size': 5}),
        ('ecualizacion', None),
    ]

    # Procesar imagen
    img_array = preprocess_for_ml(image_path, pipeline)

    # Reshape para K-Means
    h, w = img_array.shape[:2]
    img_flat = img_array.reshape(-1, 1) if len(img_array.shape) == 2 else img_array.reshape(-1, 3)

    # Aplicar K-Means
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    labels = kmeans.fit_predict(img_flat)

    # Reconstruir imagen segmentada
    segmented = labels.reshape(h, w)

    return segmented, kmeans.cluster_centers_

# Uso
segmented, centers = segment_with_kmeans("foto.jpg", n_clusters=5)
print(f"Centros de clusters: {centers}")
```

---

## 5. ⚡ Procesamiento Asíncrono

Procesar múltiples imágenes en paralelo:

```python
import asyncio
import aiohttp

async def process_image_async(session, image_path, filter_config):
    """Procesar imagen de forma asíncrona"""

    # Subir imagen
    data = aiohttp.FormData()
    data.add_field('image', open(image_path, 'rb'))

    async with session.post(f"{API_URL}/upload", data=data) as response:
        if response.status != 200:
            return None

    # Aplicar filtro
    filter_type = filter_config.get('type')
    params = filter_config.get('params')

    endpoint = 'apply-parametric' if params else 'apply-filter'
    payload = {'filter_type': filter_type}
    if params:
        payload['params'] = params

    async with session.post(
        f"{API_URL}/{endpoint}",
        json=payload
    ) as response:
        if response.status == 200:
            result = await response.json()
            return {
                'image': image_path,
                'filter': filter_type,
                'result': result['image']
            }

    return None

async def batch_process_async(images, filter_config):
    """Procesar múltiples imágenes en paralelo"""

    async with aiohttp.ClientSession() as session:
        tasks = [
            process_image_async(session, img, filter_config)
            for img in images
        ]

        results = await asyncio.gather(*tasks)
        return [r for r in results if r is not None]

# Uso
images = ["foto1.jpg", "foto2.jpg", "foto3.jpg", "foto4.jpg"]
filter_config = {'type': 'gaussiano', 'params': {'size': 9}}

results = asyncio.run(batch_process_async(images, filter_config))
print(f"✅ Procesadas {len(results)} imágenes en paralelo")
```

---

## 6. 🛠️ Custom Filters

Extender el backend con filtros personalizados:

### Paso 1: Crear nuevo módulo de filtro

```python
# app/services/filters/custom.py

import cv2
import numpy as np

def vignette(img, intensity=0.5):
    """Efecto viñeta (oscurecer bordes)"""
    rows, cols = img.shape[:2]

    # Crear máscara gaussiana
    kernel_x = cv2.getGaussianKernel(cols, cols/2)
    kernel_y = cv2.getGaussianKernel(rows, rows/2)
    kernel = kernel_y * kernel_x.T
    mask = kernel / kernel.max()

    # Aplicar máscara con intensidad
    mask = np.power(mask, intensity)

    # Aplicar a cada canal
    output = np.copy(img)
    for i in range(3):
        output[:,:,i] = output[:,:,i] * mask

    return output.astype(np.uint8)

def pixelate(img, pixel_size=10):
    """Efecto pixelado"""
    height, width = img.shape[:2]

    # Reducir tamaño
    temp = cv2.resize(img,
                      (width // pixel_size, height // pixel_size),
                      interpolation=cv2.INTER_LINEAR)

    # Agrandar de nuevo
    output = cv2.resize(temp,
                        (width, height),
                        interpolation=cv2.INTER_NEAREST)

    return output

def oil_painting(img, size=7, levels=20):
    """Efecto pintura al óleo"""
    # Usar filtro de media de intensidad
    return cv2.xphoto.oilPainting(img, size, levels)
```

### Paso 2: Agregar al procesador

```python
# En app/services/image_processor.py

from .filters import custom

# En apply_filter():
elif filter_type == 'vignette':
    result = custom.vignette(img)
elif filter_type == 'pixelate':
    result = custom.pixelate(img)

# En apply_parametric_filter():
elif filter_type == 'vignette':
    result = custom.vignette(img, params.get('intensity', 0.5))
elif filter_type == 'pixelate':
    result = custom.pixelate(img, params.get('pixel_size', 10))
```

### Paso 3: Agregar validación

```python
# En app/utils/validators.py

param_ranges = {
    # ... existentes ...
    'vignette': {
        'intensity': (0.1, 2.0)
    },
    'pixelate': {
        'pixel_size': (2, 50)
    }
}
```

### Paso 4: Usar el nuevo filtro

```python
# Aplicar viñeta
response = requests.post(
    f"{API_URL}/apply-parametric",
    json={
        'filter_type': 'vignette',
        'params': {'intensity': 0.8}
    }
)

# Aplicar pixelado
response = requests.post(
    f"{API_URL}/apply-parametric",
    json={
        'filter_type': 'pixelate',
        'params': {'pixel_size': 15}
    }
)
```

---

## 🎓 Tips y Mejores Prácticas

1. **Error Handling**: Siempre maneja errores en requests
2. **Timeouts**: Agrega timeouts a las peticiones
3. **Retry Logic**: Implementa reintentos para fallos temporales
4. **Logging**: Log todas las operaciones importantes
5. **Caché**: Considera cachear resultados comunes
6. **Validación**: Valida datos antes de enviar al servidor
7. **Compresión**: Comprime imágenes grandes antes de subir

---

**¿Más ejemplos?** Contribuye al proyecto! 🚀
