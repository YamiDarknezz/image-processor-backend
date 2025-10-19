# 📁 Estructura Completa del Proyecto

```
backend/
│
├── 📄 run.py                          # Punto de entrada principal
├── 📄 requirements.txt                # Dependencias Python
├── 📄 .env                            # Variables de entorno
├── 📄 .gitignore                      # Archivos ignorados por Git
├── 📄 README.md                       # Documentación principal
├── 📄 QUICKSTART.md                   # Guía de inicio rápido
├── 📄 FRONTEND_INTEGRATION.md         # Guía de integración
├── 📄 PROJECT_STRUCTURE.md            # Este archivo
├── 📄 test_api.py                     # Script de prueba de API
├── 📄 test_client.html                # Cliente de prueba HTML
├── 📄 setup.sh                        # Script de instalación (Linux/Mac)
├── 📄 setup.bat                       # Script de instalación (Windows)
│
├── 📁 app/                            # Aplicación Flask
│   ├── 📄 __init__.py                 # Inicialización de Flask
│   ├── 📄 config.py                   # Configuraciones
│   │
│   ├── 📁 routes/                     # Rutas/Endpoints
│   │   ├── 📄 __init__.py
│   │   └── 📄 image_routes.py         # Rutas de imágenes
│   │
│   ├── 📁 services/                   # Lógica de negocio
│   │   ├── 📄 __init__.py
│   │   ├── 📄 image_processor.py      # Procesador principal
│   │   │
│   │   └── 📁 filters/                # Módulos de filtros
│   │       ├── 📄 __init__.py
│   │       ├── 📄 spatial.py          # Filtros espaciales
│   │       ├── 📄 segmentation.py     # Segmentación
│   │       ├── 📄 transformations.py  # Transformaciones
│   │       ├── 📄 morphology.py       # Morfología
│   │       ├── 📄 color.py            # Espacios de color
│   │       ├── 📄 intensity.py        # Intensidad
│   │       └── 📄 effects.py          # Efectos artísticos
│   │
│   └── 📁 utils/                      # Utilidades
│       ├── 📄 __init__.py
│       ├── 📄 validators.py           # Validadores
│       └── 📄 helpers.py              # Funciones auxiliares
│
├── 📁 uploads/                        # Imágenes subidas
│   └── 📄 .gitkeep
│
├── 📁 temp/                           # Archivos temporales
│   └── 📄 .gitkeep
│
└── 📁 venv/                           # Entorno virtual (no en Git)
    └── ...

```

## 📝 Descripción de Archivos

### 🔧 Archivos de Configuración

| Archivo            | Descripción                                    |
| ------------------ | ---------------------------------------------- |
| `run.py`           | Punto de entrada del servidor Flask            |
| `requirements.txt` | Lista de dependencias Python                   |
| `.env`             | Variables de entorno (secretos, configuración) |
| `.gitignore`       | Archivos que Git debe ignorar                  |
| `setup.sh/.bat`    | Scripts de instalación automática              |

### 📚 Documentación

| Archivo                   | Descripción                            |
| ------------------------- | -------------------------------------- |
| `README.md`               | Documentación completa del proyecto    |
| `QUICKSTART.md`           | Guía de inicio rápido (5 minutos)      |
| `FRONTEND_INTEGRATION.md` | Cómo integrar con frontend             |
| `PROJECT_STRUCTURE.md`    | Estructura del proyecto (este archivo) |

### 🧪 Archivos de Prueba

| Archivo            | Descripción                         |
| ------------------ | ----------------------------------- |
| `test_api.py`      | Script Python para probar endpoints |
| `test_client.html` | Cliente web completo de prueba      |

### 🎯 Aplicación Flask (`app/`)

#### Core

- `__init__.py` - Inicializa Flask, CORS, blueprints
- `config.py` - Configuraciones (desarrollo, producción)

#### Routes (`routes/`)

- `image_routes.py` - Todos los endpoints API:
  - `GET /api/health` - Health check
  - `GET /api/filters` - Lista de filtros
  - `POST /api/upload` - Subir imagen
  - `POST /api/apply-filter` - Aplicar filtro simple
  - `POST /api/apply-parametric` - Aplicar filtro con parámetros
  - `GET /api/download` - Descargar imagen procesada
  - `POST /api/reset` - Resetear procesador

#### Services (`services/`)

- `image_processor.py` - Procesador principal que:
  - Carga imágenes
  - Aplica filtros (simples y paramétricos)
  - Guarda resultados
  - Maneja estado de imágenes

#### Filters (`services/filters/`)

| Módulo               | Filtros Implementados                                                                    | Cantidad       |
| -------------------- | ---------------------------------------------------------------------------------------- | -------------- |
| `spatial.py`         | Promedio, Mediana, Gaussiano, Bilateral, Mínimo, Máximo, Laplaciano, Sharpen, Paso Bajo  | 9              |
| `segmentation.py`    | Umbral Global, Umbral Adaptativo, Otsu, Binarización, Canny, HSV Segmentación, Bin+Morfo | 7              |
| `transformations.py` | Rotación, Escalado, Traslación, Volteo H/V, Afín, Perspectiva, Recorte                   | 8              |
| `morphology.py`      | Erosión, Dilatación, Apertura, Clausura, Gradiente, Top Hat, Black Hat                   | 7              |
| `color.py`           | Grises, HSV, LAB, Canales R/G/B/H/S/V, Colormap                                          | 10             |
| `intensity.py`       | Inversión, Ecualización, CLAHE, Gamma, Logaritmo, Raíz, Brillo, Contraste                | 8              |
| `effects.py`         | Lápiz, Desenfoque Selectivo, Cómic, Caricatura, Sepia                                    | 5              |
| **TOTAL**            |                                                                                          | **54 filtros** |

#### Utils (`utils/`)

- `validators.py` - Validación de archivos y parámetros
- `helpers.py` - Funciones auxiliares (base64, conversiones)

### 📦 Carpetas de Datos

- `uploads/` - Imágenes originales subidas por usuarios
- `temp/` - Imágenes procesadas temporalmente
- `venv/` - Entorno virtual Python (no se sube a Git)

## 🔄 Flujo de Datos

```
Usuario → Frontend → API Endpoint → Validator → Image Processor → Filter → Response
                          ↓                              ↓
                      uploads/                        temp/
```

### Ejemplo: Aplicar Filtro Gaussiano

1. **Frontend** envía `POST /api/apply-parametric`
2. **image_routes.py** recibe la petición
3. **validators.py** valida parámetros
4. **image_processor.py** carga la imagen desde memoria
5. **spatial.py** ejecuta `gaussiano(img, size=9)`
6. **image_processor.py** guarda resultado en `temp/`
7. **helpers.py** convierte imagen a base64
8. **image_routes.py** devuelve JSON con imagen

## 📊 Estadísticas del Proyecto

```
📁 Archivos Python: 20
📄 Archivos de configuración: 6
📚 Archivos de documentación: 4
🧪 Archivos de prueba: 2
🎨 Filtros implementados: 54
📡 Endpoints API: 7
📦 Dependencias: 7
```

## 🔑 Archivos Críticos

### No pueden faltar:

```
✅ run.py
✅ requirements.txt
✅ app/__init__.py
✅ app/config.py
✅ app/routes/image_routes.py
✅ app/services/image_processor.py
✅ Todos los archivos en app/services/filters/
```

### Opcionales pero recomendados:

```
📄 .env (usa valores por defecto si no existe)
📄 .gitignore (para control de versiones)
📄 test_api.py (para pruebas)
📄 test_client.html (para desarrollo rápido)
```

## 🚀 Próximos Pasos

### Backend

- [ ] Agregar más filtros avanzados
- [ ] Implementar caché con Redis
- [ ] Agregar autenticación JWT
- [ ] Implementar rate limiting
- [ ] Agregar logging estructurado
- [ ] Crear tests unitarios
- [ ] Optimizar procesamiento con async

### Infraestructura

- [ ] Crear Dockerfile
- [ ] Setup CI/CD
- [ ] Configurar monitoring
- [ ] Implementar CDN para imágenes
- [ ] Agregar compresión de respuestas

### Documentación

- [ ] Swagger/OpenAPI docs
- [ ] Tutorial en video
- [ ] Blog post
- [ ] Ejemplos avanzados

## 📖 Comandos Útiles

```bash
# Crear toda la estructura de carpetas
mkdir -p app/{routes,services/filters,utils} uploads temp

# Crear todos los __init__.py
touch app/__init__.py app/routes/__init__.py app/services/__init__.py
touch app/services/filters/__init__.py app/utils/__init__.py

# Ver estructura de carpetas
tree -I 'venv|__pycache__|*.pyc'

# Contar líneas de código
find . -name "*.py" -type f -exec wc -l {} + | tail -1

# Buscar TODOs
grep -r "TODO" app/

# Ver tamaño de archivos
du -sh *
```

## 🎓 Convenciones del Código

- **Nombres de archivos**: snake_case
- **Nombres de clases**: PascalCase
- **Nombres de funciones**: snake_case
- **Constantes**: UPPER_CASE
- **Imports**: Orden estándar (stdlib → third-party → local)
- **Docstrings**: Triple comillas para todas las funciones
- **Línea máxima**: 100 caracteres (PEP 8 flexible)

## 🔐 Seguridad

Archivos con información sensible:

```
.env          # Variables de entorno, secretos
uploads/*     # Imágenes de usuarios
temp/*        # Imágenes procesadas
venv/*        # Entorno virtual
```

**Todos deben estar en `.gitignore`**

---

**Última actualización**: 2025
**Versión**: 1.0.0
**Autor**: Basado en proyecto PyQt5 original
