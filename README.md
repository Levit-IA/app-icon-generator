# App Icon Generator

Script local en Python que genera automáticamente todos los iconos de una app móvil (iOS y Android) a partir de una única imagen PNG cuadrada de 1024x1024.

El resultado es un archivo ZIP listo para extraer e integrar en tus proyectos.

## Estructura del proyecto

```
app-icon-generator/
├── generate_icons.py       # Script principal
├── requirements.txt        # Dependencias
├── README.md               # Este archivo
├── images/                 # Aquí colocas la imagen maestra
├── output/                 # Aquí se genera el ZIP
└── src/
    ├── __init__.py
    ├── config.py           # Configuración centralizada (tamaños, rutas, nombres)
    ├── validator.py        # Validación de la imagen de entrada
    ├── resizer.py          # Funciones de redimensionado
    ├── ios_generator.py    # Generador de iconos iOS
    ├── android_generator.py # Generador de iconos Android
    └── packager.py         # Empaquetado en ZIP
```

## Requisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

## Instalación

```bash
# Clonar o copiar el proyecto
cd app-icon-generator

# Instalar dependencias
pip install -r requirements.txt
```

La única dependencia es **Pillow** (biblioteca de procesamiento de imágenes).

## Uso

### 1. Colocar la imagen

Coloca tu imagen PNG de 1024x1024 píxeles dentro de la carpeta `images/`:

```
images/mi_app.png
```

La imagen debe cumplir:
- Formato: PNG
- Dimensiones: exactamente 1024x1024 píxeles
- Proporción: cuadrada

### 2. Ejecutar el script

**Si hay una sola imagen en `images/`:**

```bash
python generate_icons.py
```

**Si hay varias imágenes, especifica cuál usar:**

```bash
python generate_icons.py mi_app.png
```

### 3. Recoger el resultado

El ZIP se genera en `output/` con el nombre de la imagen:

```
output/mi_app.zip
```

## Estructura de salida

El ZIP contiene directamente:

```
android/
├── mipmap-mdpi/
│   ├── ic_launcher.png              (48x48)
│   ├── ic_launcher_round.png        (48x48)
│   ├── ic_launcher_foreground.png   (108x108)
│   └── ic_launcher_background.png   (108x108)
├── mipmap-hdpi/
│   ├── ic_launcher.png              (72x72)
│   ├── ic_launcher_round.png        (72x72)
│   ├── ic_launcher_foreground.png   (162x162)
│   └── ic_launcher_background.png   (162x162)
├── mipmap-xhdpi/
│   ├── ic_launcher.png              (96x96)
│   ├── ic_launcher_round.png        (96x96)
│   ├── ic_launcher_foreground.png   (216x216)
│   └── ic_launcher_background.png   (216x216)
├── mipmap-xxhdpi/
│   ├── ic_launcher.png              (144x144)
│   ├── ic_launcher_round.png        (144x144)
│   ├── ic_launcher_foreground.png   (324x324)
│   └── ic_launcher_background.png   (324x324)
├── mipmap-xxxhdpi/
│   ├── ic_launcher.png              (192x192)
│   ├── ic_launcher_round.png        (192x192)
│   ├── ic_launcher_foreground.png   (432x432)
│   └── ic_launcher_background.png   (432x432)
└── xml-references/
    ├── ic_launcher.xml
    ├── ic_launcher_round.xml
    └── INSTRUCCIONES.txt

ios/
└── AppIcon.appiconset/
    ├── Contents.json
    ├── iphone-notification@2x.png   (40x40)
    ├── iphone-notification@3x.png   (60x60)
    ├── iphone-settings@2x.png       (58x58)
    ├── iphone-settings@3x.png       (87x87)
    ├── iphone-spotlight@2x.png      (80x80)
    ├── iphone-spotlight@3x.png      (120x120)
    ├── iphone-app@2x.png            (120x120)
    ├── iphone-app@3x.png            (180x180)
    ├── ipad-notification.png         (20x20)
    ├── ipad-notification@2x.png     (40x40)
    ├── ipad-settings.png             (29x29)
    ├── ipad-settings@2x.png         (58x58)
    ├── ipad-spotlight.png            (40x40)
    ├── ipad-spotlight@2x.png        (80x80)
    ├── ipad-app.png                  (76x76)
    ├── ipad-app@2x.png              (152x152)
    ├── ipad-pro-app@2x.png          (167x167)
    └── app-store-1024.png            (1024x1024)
```

## Integración en proyecto iOS / Xcode

1. Descomprime el ZIP
2. Copia la carpeta `ios/AppIcon.appiconset/` completa
3. Reemplaza la carpeta `AppIcon.appiconset` existente en tu proyecto Xcode:
   ```
   TuProyecto/Assets.xcassets/AppIcon.appiconset/
   ```
4. Abre Xcode, ve a Assets.xcassets y verifica que todos los iconos aparecen correctamente

## Integración en proyecto Android

### Iconos clásicos

1. Descomprime el ZIP
2. Copia el contenido de cada carpeta `mipmap-*` a las carpetas correspondientes en tu proyecto:
   ```
   app/src/main/res/mipmap-mdpi/ic_launcher.png
   app/src/main/res/mipmap-mdpi/ic_launcher_round.png
   app/src/main/res/mipmap-hdpi/ic_launcher.png
   ...etc
   ```

### Adaptive Icons

1. Copia los archivos `ic_launcher_foreground.png` e `ic_launcher_background.png` de cada carpeta `mipmap-*` a las carpetas correspondientes de tu proyecto
2. Copia los archivos XML de `android/xml-references/` a:
   ```
   app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml
   app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml
   ```
3. Verifica que tu `AndroidManifest.xml` tenga:
   ```xml
   android:icon="@mipmap/ic_launcher"
   android:roundIcon="@mipmap/ic_launcher_round"
   ```

## Adaptive Icons: Cómo funciona y limitaciones

### Qué son los Adaptive Icons

Android 8.0 (API 26) introdujo los **iconos adaptativos**, que separan el icono en dos capas:

- **Foreground**: la imagen/logo principal
- **Background**: el fondo detrás del logo

El sistema operativo aplica una máscara (círculo, cuadrado redondeado, squircle, etc.) según el fabricante del dispositivo. Cada capa mide **108dp** pero solo los **72dp centrales** son visibles (el sistema puede recortar hasta un 18% de cada lado para animaciones y efectos).

### Qué genera este script

Partiendo de una **única imagen maestra**, el script genera:

- **Foreground**: la imagen original centrada dentro de la zona segura (72dp de 108dp), con el resto transparente. Esto garantiza que el contenido importante no se recorte.
- **Background**: un fondo blanco sólido. Puedes personalizarlo editando `ADAPTIVE_DEFAULT_BG_COLOR` en `src/config.py`.

### Limitaciones de usar una sola imagen

- El **background siempre es un color sólido** (blanco por defecto). No es posible extraer automáticamente el fondo de una imagen arbitraria.
- Si tu imagen maestra tiene fondo transparente, el foreground se verá correctamente sobre el background blanco. Si tiene fondo opaco, la separación no será perfecta.
- Para un resultado profesional óptimo, lo ideal es proporcionar foreground y background por separado.

### Ampliación futura

La arquitectura está preparada para aceptar imágenes separadas de foreground y background. Para implementarlo:

1. Añadir parámetros opcionales `--foreground` y `--background` al script
2. Modificar `src/resizer.py` para usar la imagen de foreground directamente en la capa adaptativa
3. Modificar `src/android_generator.py` para usar la imagen de background en vez del color sólido

Los módulos `resizer.py` y `android_generator.py` ya tienen las funciones separadas para foreground y background, facilitando esta extensión.

## Errores comunes

| Error | Causa | Solución |
|-------|-------|----------|
| `No hay archivos PNG en images/` | La carpeta images/ está vacía | Coloca una imagen PNG dentro de images/ |
| `Hay N archivos PNG en images/` | Hay más de una imagen sin especificar cuál | Usa `python generate_icons.py nombre.png` |
| `La imagen debe ser PNG` | El archivo no es PNG | Convierte tu imagen a PNG |
| `La imagen debe ser cuadrada` | La imagen no es cuadrada | Usa una imagen cuadrada |
| `La imagen debe medir 1024x1024` | Dimensiones incorrectas | Redimensiona tu imagen a 1024x1024 |
| `No se encontró 'X' en images/` | El nombre indicado no existe | Verifica el nombre del archivo |
| `ModuleNotFoundError: No module named 'PIL'` | Pillow no está instalado | Ejecuta `pip install -r requirements.txt` |

## Licencia

## Licencia

Este proyecto se distribuye únicamente para uso personal.

Se permite usar, modificar y adaptar el código para proyectos personales o de aprendizaje.  
No está permitido el uso comercial, la redistribución ni la inclusión de este software en productos o servicios de pago sin permiso explícito del autor.

© 2026 Levit_IA
