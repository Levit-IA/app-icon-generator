"""
Generador de iconos para Android.
Genera iconos clásicos por densidad, iconos redondos y estructura para adaptive icons.
"""

from pathlib import Path

from PIL import Image, ImageDraw

from .config import (
    ADAPTIVE_DEFAULT_BG_COLOR,
    ADAPTIVE_ICON_LAYER_SIZES,
    ADAPTIVE_SAFE_ZONE_RATIO,
    ANDROID_BASE_DIR,
    ANDROID_BACKGROUND_FILENAME,
    ANDROID_DENSITIES,
    ANDROID_FOREGROUND_FILENAME,
    ANDROID_ICON_FILENAME,
    ANDROID_ROUND_ICON_FILENAME,
)
from .resizer import (
    create_adaptive_background,
    create_adaptive_foreground,
    resize_image,
)


def _create_round_icon(img: Image.Image, size: int) -> Image.Image:
    """Crea un icono circular a partir de la imagen cuadrada."""
    resized = resize_image(img, size)

    # Crear máscara circular
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, size - 1, size - 1), fill=255)

    # Aplicar máscara
    result = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    result.paste(resized, (0, 0), mask)

    return result


def generate_android_icons(img: Image.Image, temp_dir: Path) -> Path:
    """
    Genera todos los iconos Android en el directorio temporal.
    Incluye:
    - Iconos clásicos por densidad (ic_launcher.png)
    - Iconos redondos por densidad (ic_launcher_round.png)
    - Capas foreground/background para adaptive icons
    - Archivos XML de referencia para adaptive icons

    Retorna la ruta al directorio android/ generado.
    """
    android_dir = temp_dir / ANDROID_BASE_DIR
    android_dir.mkdir(parents=True, exist_ok=True)

    # --- Iconos clásicos y redondos ---
    for density_folder, size in ANDROID_DENSITIES.items():
        density_dir = android_dir / density_folder
        density_dir.mkdir(parents=True, exist_ok=True)

        # Icono cuadrado estándar
        icon = resize_image(img, size)
        icon.save(density_dir / ANDROID_ICON_FILENAME, "PNG")

        # Icono redondo
        round_icon = _create_round_icon(img, size)
        round_icon.save(density_dir / ANDROID_ROUND_ICON_FILENAME, "PNG")

    # --- Adaptive Icons ---
    for density_folder, layer_size in ADAPTIVE_ICON_LAYER_SIZES.items():
        density_dir = android_dir / density_folder
        density_dir.mkdir(parents=True, exist_ok=True)

        # Foreground: imagen centrada en zona segura
        fg = create_adaptive_foreground(img, layer_size, ADAPTIVE_SAFE_ZONE_RATIO)
        fg.save(density_dir / ANDROID_FOREGROUND_FILENAME, "PNG")

        # Background: color sólido
        bg = create_adaptive_background(layer_size, ADAPTIVE_DEFAULT_BG_COLOR)
        bg.save(density_dir / ANDROID_BACKGROUND_FILENAME, "PNG")

    # --- Archivos XML de referencia ---
    _generate_xml_files(android_dir)

    return android_dir


def _generate_xml_files(android_dir: Path):
    """Genera los archivos XML necesarios para adaptive icons en Android."""
    xml_dir = android_dir / "xml-references"
    xml_dir.mkdir(parents=True, exist_ok=True)

    # ic_launcher.xml - referencia para adaptive icon
    ic_launcher_xml = """\
<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@mipmap/ic_launcher_background" />
    <foreground android:drawable="@mipmap/ic_launcher_foreground" />
</adaptive-icon>
"""
    (xml_dir / "ic_launcher.xml").write_text(ic_launcher_xml)

    # ic_launcher_round.xml - referencia para adaptive icon redondo
    ic_launcher_round_xml = """\
<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@mipmap/ic_launcher_background" />
    <foreground android:drawable="@mipmap/ic_launcher_foreground" />
</adaptive-icon>
"""
    (xml_dir / "ic_launcher_round.xml").write_text(ic_launcher_round_xml)

    # Nota explicativa
    readme_text = """\
INSTRUCCIONES PARA ADAPTIVE ICONS
==================================

Estos archivos XML son referencias para tu proyecto Android.

1. Copia ic_launcher.xml y ic_launcher_round.xml a:
   app/src/main/res/mipmap-anydpi-v26/

2. Las carpetas mipmap-* con ic_launcher_foreground.png y
   ic_launcher_background.png ya están generadas en la carpeta android/.

3. Asegúrate de que tu AndroidManifest.xml tenga:
   android:icon="@mipmap/ic_launcher"
   android:roundIcon="@mipmap/ic_launcher_round"

4. Si quieres usar un color sólido como background en vez de imagen,
   reemplaza en el XML:
   <background android:drawable="@color/ic_launcher_background" />
   Y define el color en res/values/colors.xml

NOTA: El foreground fue generado automáticamente desde una imagen maestra
única. Para mejores resultados, proporciona imágenes separadas de
foreground y background. Ver README del proyecto.
"""
    (xml_dir / "INSTRUCCIONES.txt").write_text(readme_text)
