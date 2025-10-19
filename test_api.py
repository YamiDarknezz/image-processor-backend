"""
Script de prueba para la API de procesamiento de imágenes
Uso: python test_api.py <ruta_imagen>
"""

import requests
import json
import sys
import os

BASE_URL = "http://localhost:5000/api"

def test_health():
    """Probar endpoint de health"""
    print("🔍 Probando health check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_get_filters():
    """Obtener lista de filtros"""
    print("📋 Obteniendo lista de filtros...")
    response = requests.get(f"{BASE_URL}/filters")
    data = response.json()
    print(f"Status: {response.status_code}")
    print(f"Categorías de filtros: {list(data['filters'].keys())}")
    print(f"Filtros paramétricos: {len(data['parametric_filters'])}\n")

def test_upload(image_path):
    """Subir imagen"""
    print(f"📤 Subiendo imagen: {image_path}...")
    
    if not os.path.exists(image_path):
        print(f"❌ Error: No se encontró la imagen {image_path}")
        return False
    
    with open(image_path, 'rb') as f:
        files = {'image': f}
        response = requests.post(f"{BASE_URL}/upload", files=files)
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Imagen subida: {data['filename']}")
        print(f"Base64 length: {len(data.get('image', ''))}\n")
        return True
    else:
        print(f"❌ Error: {response.json()}\n")
        return False

def test_simple_filter(filter_name):
    """Aplicar filtro simple"""
    print(f"🎨 Aplicando filtro: {filter_name}...")
    
    payload = {"filter_type": filter_name}
    response = requests.post(
        f"{BASE_URL}/apply-filter",
        json=payload,
        headers={'Content-Type': 'application/json'}
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Filtro aplicado: {data['filter']}")
        print(f"Base64 length: {len(data.get('image', ''))}\n")
        return True
    else:
        print(f"❌ Error: {response.json()}\n")
        return False

def test_parametric_filter(filter_name, params):
    """Aplicar filtro paramétrico"""
    print(f"🎨 Aplicando filtro paramétrico: {filter_name}...")
    print(f"Parámetros: {params}")
    
    payload = {
        "filter_type": filter_name,
        "params": params
    }
    response = requests.post(
        f"{BASE_URL}/apply-parametric",
        json=payload,
        headers={'Content-Type': 'application/json'}
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Filtro aplicado: {data['filter']}")
        print(f"Parámetros usados: {data['params']}")
        print(f"Base64 length: {len(data.get('image', ''))}\n")
        return True
    else:
        print(f"❌ Error: {response.json()}\n")
        return False

def test_download(output_path="test_output.png"):
    """Descargar imagen procesada"""
    print(f"💾 Descargando imagen procesada...")
    
    response = requests.get(f"{BASE_URL}/download")
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        with open(output_path, 'wb') as f:
            f.write(response.content)
        print(f"✅ Imagen guardada en: {output_path}\n")
        return True
    else:
        print(f"❌ Error al descargar\n")
        return False

def test_reset():
    """Resetear procesador"""
    print("🔄 Reseteando procesador...")
    
    response = requests.post(f"{BASE_URL}/reset")
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def run_full_test(image_path):
    """Ejecutar batería completa de pruebas"""
    print("=" * 60)
    print("🧪 INICIANDO PRUEBAS DE API")
    print("=" * 60 + "\n")
    
    # 1. Health check
    test_health()
    
    # 2. Obtener filtros disponibles
    test_get_filters()
    
    # 3. Subir imagen
    if not test_upload(image_path):
        print("❌ No se pudo subir la imagen. Abortando pruebas.")
        return
    
    # 4. Probar filtros simples
    simple_filters = ['grises', 'promedio', 'mediana', 'inversion']
    for filter_name in simple_filters:
        test_simple_filter(filter_name)
    
    # 5. Probar filtros paramétricos
    parametric_tests = [
        ('gaussiano', {'size': 9}),
        ('rotacion', {'angle': 45}),
        ('brillo', {'valor': 50}),
        ('umbral_global', {'threshold': 128}),
    ]
    
    for filter_name, params in parametric_tests:
        test_parametric_filter(filter_name, params)
    
    # 6. Descargar última imagen procesada
    test_download("test_resultado.png")
    
    # 7. Reset
    test_reset()
    
    print("=" * 60)
    print("✅ PRUEBAS COMPLETADAS")
    print("=" * 60)

def main():
    if len(sys.argv) < 2:
        print("Uso: python test_api.py <ruta_imagen>")
        print("\nEjemplo:")
        print("  python test_api.py imagen.jpg")
        print("\nO ejecuta pruebas individuales:")
        print("  python test_api.py --health")
        print("  python test_api.py --filters")
        sys.exit(1)
    
    arg = sys.argv[1]
    
    # Comandos especiales
    if arg == "--health":
        test_health()
    elif arg == "--filters":
        test_get_filters()
    elif arg == "--reset":
        test_reset()
    else:
        # Prueba completa con imagen
        run_full_test(arg)

if __name__ == "__main__":
    main()