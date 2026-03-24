"""
Validación de la imagen maestra de entrada.
"""

from pathlib import Path

from PIL import Image

from .config import MASTER_FORMAT, MASTER_SIZE


def validate_image(image_path: Path) -> Image.Image:
    """
    Valida que la imagen cumpla todos los requisitos:
    - Existe y es un archivo
    - Es formato PNG
    - Es cuadrada
    - Mide exactamente 1024x1024

    Retorna el objeto Image abierto si es válido, o lanza ValueError con mensaje claro.
    """
    if not image_path.exists():
        raise ValueError(f"La imagen no existe: {image_path}")

    if not image_path.is_file():
        raise ValueError(f"La ruta no es un archivo: {image_path}")

    if image_path.suffix.lower() != ".png":
        raise ValueError(
            f"La imagen debe ser PNG. Se recibió: {image_path.suffix}"
        )

    try:
        img = Image.open(image_path)
    except Exception as e:
        raise ValueError(f"No se pudo abrir la imagen: {e}")

    if img.format != MASTER_FORMAT:
        raise ValueError(
            f"El formato interno de la imagen debe ser {MASTER_FORMAT}. "
            f"Se detectó: {img.format}"
        )

    width, height = img.size
    if width != height:
        raise ValueError(
            f"La imagen debe ser cuadrada. Se recibió: {width}x{height}"
        )

    if width != MASTER_SIZE or height != MASTER_SIZE:
        raise ValueError(
            f"La imagen debe medir {MASTER_SIZE}x{MASTER_SIZE}. "
            f"Se recibió: {width}x{height}"
        )

    # Convertir a RGBA para preservar transparencia
    if img.mode != "RGBA":
        img = img.convert("RGBA")

    return img
