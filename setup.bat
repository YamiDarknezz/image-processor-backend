@echo off
chcp 65001 >nul
echo ========================================
echo 🚀 Configurando Backend de Procesamiento de Imágenes
echo ========================================
echo.

REM Verificar Python
echo 1. Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python no está instalado
    pause
    exit /b 1
)
python --version
echo ✅ Python encontrado
echo.

REM Crear entorno virtual
echo 2. Creando entorno virtual...
if exist .venv (
    echo ⚠️ El entorno virtual ya existe
) else (
    python -m venv venv
    echo ✅ Entorno virtual creado
)
echo.

REM Activar entorno virtual
echo 3. Activando entorno virtual...
call .venv\Scripts\activate.bat
echo ✅ Entorno virtual activado
echo.

REM Actualizar pip
echo 4. Actualizando pip...
python -m pip install --upgrade pip
echo.

REM Instalar dependencias
echo 5. Instalando dependencias...
pip install -r requirements.txt
echo ✅ Dependencias instaladas
echo.

REM Crear carpetas
echo 6. Creando carpetas necesarias...
if not exist uploads mkdir uploads
if not exist temp mkdir temp
type nul > uploads\.gitkeep
type nul > temp\.gitkeep
echo ✅ Carpetas creadas
echo.

REM Verificar instalación
echo 7. Verificando instalación...
python -c "import cv2, flask, numpy; print('✅ Todas las librerías instaladas correctamente')"
echo.

REM Resumen
echo.
echo ========================================
echo ✅ INSTALACIÓN COMPLETADA
echo ========================================
echo.
echo Para probar con una imagen:
echo   python test_api.py ruta\a\imagen.jpg
echo.
echo Abre test_client.html en tu navegador para usar la interfaz web
echo.
pause ejecutar el servidor:
echo   venv\Scripts\activate
echo   python run.py
echo.
echo El servidor estará disponible en:
echo   http://localhost:5000
echo.
echo Para probar la API:
echo   curl http://localhost:5000/api/health
echo.
echo Para