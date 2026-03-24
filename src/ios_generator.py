"""
Generador de iconos para iOS.
Genera la estructura AppIcon.appiconset con todos los tamaños y Contents.json.
"""

import json
from pathlib import Path

from PIL import Image

from .config import IOS_APPICONSET_DIR, IOS_BASE_DIR, IOS_ICON_SPECS
from .resizer import resize_image


def generate_ios_icons(img: Image.Image, temp_dir: Path) -> Path:
    """
    Genera todos los iconos iOS y el Contents.json en el directorio temporal.
    Retorna la ruta al directorio ios/ generado.
    """
    ios_dir = temp_dir / IOS_BASE_DIR / IOS_APPICONSET_DIR
    ios_dir.mkdir(parents=True, exist_ok=True)

    contents_images = []

    for filename, size_px, idiom, scale, point_size in IOS_ICON_SPECS:
        icon = resize_image(img, size_px)

        # App Store icon no soporta transparencia
        if idiom == "ios-marketing":
            background = Image.new("RGBA", icon.size, (255, 255, 255, 255))
            background.paste(icon, mask=icon)
            icon = background

        icon.save(ios_dir / filename, "PNG")

        # Construir entrada para Contents.json
        size_str = (
            f"{int(point_size)}x{int(point_size)}"
            if point_size == int(point_size)
            else f"{point_size}x{point_size}"
        )

        contents_images.append(
            {
                "filename": filename,
                "idiom": idiom,
                "scale": scale,
                "size": size_str,
            }
        )

    contents = {
        "images": contents_images,
        "info": {"author": "app-icon-generator", "version": 1},
    }

    contents_path = ios_dir / "Contents.json"
    contents_path.write_text(json.dumps(contents, indent=2, ensure_ascii=False))

    return temp_dir / IOS_BASE_DIR
