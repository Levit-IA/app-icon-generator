"""
Funciones de redimensionado de imágenes con alta calidad.
"""

from PIL import Image

from .config import RESAMPLE_FILTER

# Mapa de filtros de Pillow
_RESAMPLE_FILTERS = {
    "LANCZOS": Image.Resampling.LANCZOS,
    "BICUBIC": Image.Resampling.BICUBIC,
    "BILINEAR": Image.Resampling.BILINEAR,
}


def get_resample_filter():
    return _RESAMPLE_FILTERS.get(RESAMPLE_FILTER, Image.Resampling.LANCZOS)


def resize_image(img: Image.Image, size: int) -> Image.Image:
    """Redimensiona la imagen a size x size manteniendo calidad y transparencia."""
    return img.resize((size, size), get_resample_filter())


def create_adaptive_foreground(
    img: Image.Image, layer_size: int, safe_zone_ratio: float
) -> Image.Image:
    """
    Crea la capa foreground para adaptive icons de Android.

    La imagen original se coloca centrada dentro de la zona segura (72/108 del total).
    El resto queda transparente, permitiendo que el sistema recorte sin perder contenido
    importante.
    """
    # Tamaño de la zona segura dentro de la capa
    safe_size = int(layer_size * safe_zone_ratio)

    # Redimensionar la imagen original al tamaño de la zona segura
    resized = img.resize((safe_size, safe_size), get_resample_filter())

    # Crear capa transparente del tamaño total
    layer = Image.new("RGBA", (layer_size, layer_size), (0, 0, 0, 0))

    # Centrar la imagen en la capa
    offset = (layer_size - safe_size) // 2
    layer.paste(resized, (offset, offset), resized)

    return layer


def create_adaptive_background(
    layer_size: int, bg_color: tuple
) -> Image.Image:
    """
    Crea la capa background para adaptive icons.
    En esta primera versión, genera un fondo de color sólido.
    """
    return Image.new("RGBA", (layer_size, layer_size), bg_color)
