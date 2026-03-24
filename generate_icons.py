#!/usr/bin/env python3
"""
App Icon Generator
==================
Genera automáticamente todos los iconos de una app móvil (iOS + Android)
a partir de una imagen PNG cuadrada de 1024x1024.

Uso:
    python generate_icons.py                    # Si hay una sola imagen en images/
    python generate_icons.py mi_app.png         # Imagen específica dentro de images/
"""

import shutil
import sys
import tempfile
from pathlib import Path

from src.android_generator import generate_android_icons
from src.config import IMAGES_DIR, OUTPUT_DIR
from src.ios_generator import generate_ios_icons
from src.packager import create_zip
from src.validator import validate_image


def resolve_image() -> Path:
    """
    Determina qué imagen procesar:
    - Si se pasa un argumento, usa ese nombre dentro de images/
    - Si no, busca la única imagen PNG en images/
    """
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)

    if len(sys.argv) > 1:
        image_name = sys.argv[1]
        image_path = IMAGES_DIR / image_name
        if not image_path.exists():
            print(f"Error: No se encontró '{image_name}' en {IMAGES_DIR}/")
            sys.exit(1)
        return image_path

    # Buscar PNGs en images/
    png_files = list(IMAGES_DIR.glob("*.png"))

    if len(png_files) == 0:
        print(f"Error: No hay archivos PNG en {IMAGES_DIR}/")
        print("Coloca una imagen PNG de 1024x1024 dentro de la carpeta images/")
        sys.exit(1)

    if len(png_files) > 1:
        print(f"Error: Hay {len(png_files)} archivos PNG en {IMAGES_DIR}/:")
        for f in sorted(png_files):
            print(f"  - {f.name}")
        print("\nEspecifica cuál usar: python generate_icons.py <nombre>.png")
        sys.exit(1)

    return png_files[0]


def main():
    print("=" * 50)
    print("  App Icon Generator")
    print("=" * 50)
    print()

    # 1. Resolver imagen de entrada
    image_path = resolve_image()
    base_name = image_path.stem
    print(f"Imagen de entrada: {image_path.name}")

    # 2. Validar imagen
    print("Validando imagen...")
    try:
        img = validate_image(image_path)
    except ValueError as e:
        print(f"Error de validación: {e}")
        sys.exit(1)
    print(f"  Imagen válida: {img.size[0]}x{img.size[1]} {img.mode}")

    # 3. Crear directorio temporal para generar la estructura
    temp_dir = Path(tempfile.mkdtemp(prefix="app_icons_"))

    try:
        # 4. Generar iconos iOS
        print("Generando iconos iOS...")
        ios_dir = generate_ios_icons(img, temp_dir)
        ios_count = len(list(ios_dir.rglob("*.png")))
        print(f"  {ios_count} iconos iOS generados")

        # 5. Generar iconos Android
        print("Generando iconos Android...")
        android_dir = generate_android_icons(img, temp_dir)
        android_count = len(list(android_dir.rglob("*.png")))
        print(f"  {android_count} iconos Android generados")

        # 6. Empaquetar en ZIP
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        zip_path = OUTPUT_DIR / f"{base_name}.zip"
        print(f"Empaquetando en {zip_path.name}...")
        create_zip(temp_dir, zip_path)

    finally:
        # Limpiar directorio temporal
        shutil.rmtree(temp_dir, ignore_errors=True)

    print()
    print(f"ZIP generado: {zip_path}")
    print(f"Tamaño: {zip_path.stat().st_size / 1024:.1f} KB")
    print()
    print("Contenido del ZIP:")
    print("  android/")
    print("    mipmap-mdpi/      (ic_launcher, ic_launcher_round, foreground, background)")
    print("    mipmap-hdpi/      ...")
    print("    mipmap-xhdpi/     ...")
    print("    mipmap-xxhdpi/    ...")
    print("    mipmap-xxxhdpi/   ...")
    print("    xml-references/   (adaptive icon XMLs)")
    print("  ios/")
    print("    AppIcon.appiconset/  (todos los tamaños + Contents.json)")
    print()
    print("Listo.")


if __name__ == "__main__":
    main()
