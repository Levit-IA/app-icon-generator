"""
Configuración centralizada de tamaños, nombres y rutas para la generación de iconos.
"""

from pathlib import Path

# --- Rutas del proyecto ---
PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = PROJECT_ROOT / "images"
OUTPUT_DIR = PROJECT_ROOT / "output"

# --- Requisitos de la imagen maestra ---
MASTER_SIZE = 1024
MASTER_FORMAT = "PNG"

# --- Configuración iOS ---
# Estructura: ios/AppIcon.appiconset/
IOS_BASE_DIR = "ios"
IOS_APPICONSET_DIR = "AppIcon.appiconset"

# Tamaños iOS requeridos (punto_size x scale = pixel_size)
# Formato: (filename, size_pixels, idiom, scale, point_size)
IOS_ICON_SPECS = [
    # iPhone Notification
    ("iphone-notification@2x.png", 40, "iphone", "2x", 20),
    ("iphone-notification@3x.png", 60, "iphone", "3x", 20),
    # iPhone Settings
    ("iphone-settings@2x.png", 58, "iphone", "2x", 29),
    ("iphone-settings@3x.png", 87, "iphone", "3x", 29),
    # iPhone Spotlight
    ("iphone-spotlight@2x.png", 80, "iphone", "2x", 40),
    ("iphone-spotlight@3x.png", 120, "iphone", "3x", 40),
    # iPhone App
    ("iphone-app@2x.png", 120, "iphone", "2x", 60),
    ("iphone-app@3x.png", 180, "iphone", "3x", 60),
    # iPad Notification
    ("ipad-notification.png", 20, "ipad", "1x", 20),
    ("ipad-notification@2x.png", 40, "ipad", "2x", 20),
    # iPad Settings
    ("ipad-settings.png", 29, "ipad", "1x", 29),
    ("ipad-settings@2x.png", 58, "ipad", "2x", 29),
    # iPad Spotlight
    ("ipad-spotlight.png", 40, "ipad", "1x", 40),
    ("ipad-spotlight@2x.png", 80, "ipad", "2x", 40),
    # iPad App
    ("ipad-app.png", 76, "ipad", "1x", 76),
    ("ipad-app@2x.png", 152, "ipad", "2x", 76),
    # iPad Pro App
    ("ipad-pro-app@2x.png", 167, "ipad", "2x", 83.5),
    # App Store
    ("app-store-1024.png", 1024, "ios-marketing", "1x", 1024),
]

# --- Configuración Android ---
ANDROID_BASE_DIR = "android"

# Densidades Android y sus factores de escala (base = mdpi = 48dp)
# El icono launcher estándar es 48dp
ANDROID_DENSITIES = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}

# Nombre del icono launcher estándar
ANDROID_ICON_FILENAME = "ic_launcher.png"
ANDROID_ROUND_ICON_FILENAME = "ic_launcher_round.png"

# --- Adaptive Icons Android ---
# Los iconos adaptativos usan capas de 108dp donde el área visible es 72dp (66.67%)
# El sistema puede recortar hasta un 18% de cada lado
ADAPTIVE_ICON_LAYER_SIZES = {
    "mipmap-mdpi": 108,
    "mipmap-hdpi": 162,
    "mipmap-xhdpi": 216,
    "mipmap-xxhdpi": 324,
    "mipmap-xxxhdpi": 432,
}

ANDROID_FOREGROUND_FILENAME = "ic_launcher_foreground.png"
ANDROID_BACKGROUND_FILENAME = "ic_launcher_background.png"

# Proporción del área visible dentro de la capa adaptativa (72/108)
ADAPTIVE_SAFE_ZONE_RATIO = 72 / 108

# Color de fondo por defecto para adaptive icons cuando se usa imagen maestra única
ADAPTIVE_DEFAULT_BG_COLOR = (255, 255, 255, 255)

# Calidad de redimensionado
RESAMPLE_FILTER = "LANCZOS"
