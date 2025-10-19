# 🎨 Guía de Integración con Frontend

Esta guía te ayudará a integrar el backend de procesamiento de imágenes con tu aplicación frontend.

## 📡 Configuración CORS

El backend ya tiene CORS habilitado para todos los orígenes (`*`). En producción, deberías restringirlo:

```python
# En app/__init__.py
CORS(app, resources={
    r"/api/*": {
        "origins": ["http://localhost:3000", "https://tudominio.com"],
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type"]
    }
})
```

## 🔄 Flujo de trabajo recomendado

1. **Subir imagen** → `POST /api/upload`
2. **Aplicar filtros** → `POST /api/apply-filter` o `/api/apply-parametric`
3. **Descargar resultado** → `GET /api/download` (opcional)
4. **Limpiar** → `POST /api/reset` (cuando el usuario cierre o cambie de imagen)

## 💻 Ejemplos de código

### JavaScript/Fetch API

```javascript
// 1. Subir imagen
async function uploadImage(file) {
  const formData = new FormData();
  formData.append("image", file);

  const response = await fetch("http://localhost:5000/api/upload", {
    method: "POST",
    body: formData,
  });

  const data = await response.json();
  return data.image; // Base64 string
}

// 2. Aplicar filtro simple
async function applyFilter(filterType) {
  const response = await fetch("http://localhost:5000/api/apply-filter", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ filter_type: filterType }),
  });

  const data = await response.json();
  return data.image; // Base64 string
}

// 3. Aplicar filtro con parámetros
async function applyParametricFilter(filterType, params) {
  const response = await fetch("http://localhost:5000/api/apply-parametric", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      filter_type: filterType,
      params: params,
    }),
  });

  const data = await response.json();
  return data.image; // Base64 string
}

// 4. Obtener filtros disponibles
async function getAvailableFilters() {
  const response = await fetch("http://localhost:5000/api/filters");
  const data = await response.json();
  return data.filters;
}

// 5. Descargar imagen
function downloadImage() {
  window.open("http://localhost:5000/api/download", "_blank");
}

// 6. Reset
async function resetProcessor() {
  await fetch("http://localhost:5000/api/reset", {
    method: "POST",
  });
}
```

### React Example

```jsx
import React, { useState, useEffect } from "react";

function ImageProcessor() {
  const [originalImage, setOriginalImage] = useState(null);
  const [processedImage, setProcessedImage] = useState(null);
  const [filters, setFilters] = useState({});
  const [loading, setLoading] = useState(false);

  const API_URL = "http://localhost:5000/api";

  // Cargar filtros disponibles
  useEffect(() => {
    fetch(`${API_URL}/filters`)
      .then((res) => res.json())
      .then((data) => setFilters(data.filters));
  }, []);

  // Subir imagen
  const handleImageUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    setLoading(true);
    const formData = new FormData();
    formData.append("image", file);

    try {
      const response = await fetch(`${API_URL}/upload`, {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      setOriginalImage(data.image);
      setProcessedImage(null);
    } catch (error) {
      console.error("Error uploading:", error);
    } finally {
      setLoading(false);
    }
  };

  // Aplicar filtro
  const applyFilter = async (filterType, params = null) => {
    if (!originalImage) return;

    setLoading(true);

    try {
      const endpoint = params ? "apply-parametric" : "apply-filter";
      const body = params
        ? { filter_type: filterType, params }
        : { filter_type: filterType };

      const response = await fetch(`${API_URL}/${endpoint}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });

      const data = await response.json();
      setProcessedImage(data.image);
    } catch (error) {
      console.error("Error applying filter:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="image-processor">
      <div className="upload-section">
        <input
          type="file"
          accept="image/*"
          onChange={handleImageUpload}
          disabled={loading}
        />
      </div>

      {originalImage && (
        <div className="images-container">
          <div className="image-box">
            <h3>Original</h3>
            <img src={originalImage} alt="Original" />
          </div>

          {processedImage && (
            <div className="image-box">
              <h3>Procesada</h3>
              <img src={processedImage} alt="Procesada" />
            </div>
          )}
        </div>
      )}

      <div className="filters-section">
        <h3>Filtros Espaciales</h3>
        {filters.spatial?.map((filter) => (
          <button
            key={filter}
            onClick={() => applyFilter(filter)}
            disabled={!originalImage || loading}
          >
            {filter}
          </button>
        ))}

        <h3>Filtros Paramétricos</h3>
        <button
          onClick={() => applyFilter("gaussiano", { size: 9 })}
          disabled={!originalImage || loading}
        >
          Gaussiano (9x9)
        </button>
        <button
          onClick={() => applyFilter("brillo", { valor: 50 })}
          disabled={!originalImage || loading}
        >
          Aumentar Brillo
        </button>
      </div>

      {loading && <div className="loader">Procesando...</div>}
    </div>
  );
}

export default ImageProcessor;
```

### Vue.js Example

```vue
<template>
  <div class="image-processor">
    <input type="file" @change="uploadImage" accept="image/*" />

    <div v-if="originalImage" class="images">
      <img :src="originalImage" alt="Original" />
      <img v-if="processedImage" :src="processedImage" alt="Procesada" />
    </div>

    <div class="filters">
      <button
        v-for="filter in filters.spatial"
        :key="filter"
        @click="applyFilter(filter)"
        :disabled="!originalImage"
      >
        {{ filter }}
      </button>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      originalImage: null,
      processedImage: null,
      filters: {},
      apiUrl: "http://localhost:5000/api",
    };
  },

  mounted() {
    this.loadFilters();
  },

  methods: {
    async loadFilters() {
      const response = await fetch(`${this.apiUrl}/filters`);
      const data = await response.json();
      this.filters = data.filters;
    },

    async uploadImage(event) {
      const file = event.target.files[0];
      if (!file) return;

      const formData = new FormData();
      formData.append("image", file);

      const response = await fetch(`${this.apiUrl}/upload`, {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      this.originalImage = data.image;
      this.processedImage = null;
    },

    async applyFilter(filterType, params = null) {
      const endpoint = params ? "apply-parametric" : "apply-filter";
      const body = params
        ? { filter_type: filterType, params }
        : { filter_type: filterType };

      const response = await fetch(`${this.apiUrl}/${endpoint}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });

      const data = await response.json();
      this.processedImage = data.image;
    },
  },
};
</script>
```

## 📝 Parámetros de filtros

### Filtros con parámetros configurables:

```javascript
// Gaussiano
{ size: 5 }  // 1-31 (impar)

// Bilateral
{ d: 9, sigma: 75 }  // d: 5-25, sigma: 10-200

// Rotación
{ angle: 45 }  // -180 a 180

// Escalado
{ scale: 1.5 }  // 0.1 a 3.0

// Traslación
{ tx: 50, ty: 50 }  // -200 a 200

// Operaciones morfológicas
{ iter: 1 }  // 1-10

// Umbral global
{ threshold: 127 }  // 0-255

// Binarización
{ min: 50, max: 150 }  // 0-255

// Canny
{ t1: 100, t2: 200 }  // t1: 0-255, t2: 50-500

// Brillo
{ valor: 50 }  // -100 a 100

// Contraste
{ valor: 1.5 }  // 0.5 a 3.0

// Gamma
{ gamma: 1.0 }  // 0.5 a 3.0

// CLAHE
{ clip: 2.0 }  // 1.0 a 5.0

// Colormap
{ colormap: 2 }  // 0-12 (valores de cv2.COLORMAP_*)

// Cómic
{ levels: 8 }  // 2-32
```

## 🎯 Tips de UX

1. **Mostrar loading**: Algunos filtros pueden tardar, especialmente con imágenes grandes
2. **Previsualización**: Muestra ambas imágenes (original y procesada) lado a lado
3. **Sliders**: Para filtros paramétricos, usa sliders en lugar de inputs
4. **Historial**: Considera guardar un historial de filtros aplicados
5. **Deshacer**: Implementa un botón "Deshacer" que vuelva a cargar la original
6. **Comparación**: Agrega un botón para comparar (mostrar/ocultar imagen procesada)

## ⚡ Optimizaciones

1. **Debouncing**: Para sliders de parámetros, usa debounce para no hacer requests excesivos
2. **Caché**: Guarda filtros aplicados en el frontend para poder volver atrás
3. **WebWorkers**: Procesa imágenes en un worker para no bloquear el UI
4. **Lazy loading**: Carga los filtros disponibles solo cuando se necesiten

## 🔒 Seguridad

En producción:

1. Implementa autenticación si es necesario
2. Limita el tamaño de archivos
3. Valida formatos de imagen
4. Implementa rate limiting
5. Configura CORS correctamente
