#!/bin/bash

# Script de configuración automática del backend
# Uso: bash setup.sh

echo "🚀 Configurando Backend de Procesamiento de Imágenes..."
echo ""

# Colores
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Verificar Python
echo -e "${BLUE}1. Verificando Python...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 no está instalado${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Python $(python3 --version) encontrado${NC}"
echo ""

# Crear entorno virtual
echo -e "${BLUE}2. Creando entorno virtual...${NC}"
if [ -d "venv" ]; then
    echo -e "${RED}⚠️  El entorno virtual ya existe. ¿Deseas recrearlo? (s/n)${NC}"
    read -r response
    if [ "$response" = "s" ]; then
        rm -rf venv
        python3 -m venv venv
    fi
else
    python3 -m venv venv
fi
echo -e "${GREEN}✅ Entorno virtual creado${NC}"
echo ""

# Activar entorno virtual
echo -e "${BLUE}3. Activando entorno virtual...${NC}"
source venv/bin/activate
echo -e "${GREEN}✅ Entorno virtual activado${NC}"
echo ""

# Instalar dependencias
echo -e "${BLUE}4. Instalando dependencias...${NC}"
pip install --upgrade pip
pip install -r requirements.txt
echo -e "${GREEN}✅ Dependencias instaladas${NC}"
echo ""

# Crear carpetas
echo -e "${BLUE}5. Creando carpetas necesarias...${NC}"
mkdir -p uploads temp
touch uploads/.gitkeep
touch temp/.gitkeep
echo -e "${GREEN}✅ Carpetas creadas${NC}"
echo ""

# Verificar instalación
echo -e "${BLUE}6. Verificando instalación...${NC}"
python3 -c "import cv2, flask, numpy; print('Todas las librerías instaladas correctamente')"
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Verificación exitosa${NC}"
else
    echo -e "${RED}❌ Error en la verificación${NC}"
    exit 1
fi
echo ""

# Mostrar resumen
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}✅ INSTALACIÓN COMPLETADA${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "Para ejecutar el servidor:"
echo -e "  ${BLUE}source venv/bin/activate${NC}"
echo -e "  ${BLUE}python run.py${NC}"
echo ""
echo -e "El servidor estará disponible en:"
echo -e "  ${BLUE}http://localhost:5000${NC}"
echo ""
echo -e "Para probar la API:"
echo -e "  ${BLUE}curl http://localhost:5000/api/health${NC}"
echo ""
echo -e "Para probar con una imagen:"
echo -e "  ${BLUE}python test_api.py ruta/a/imagen.jpg${NC}"
echo ""
echo -e "Abre ${BLUE}test_client.html${NC} en tu navegador para usar la interfaz web"
echo ""