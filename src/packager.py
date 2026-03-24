"""
Empaquetado del resultado final en un archivo ZIP.
"""

import zipfile
from pathlib import Path


def create_zip(source_dir: Path, output_path: Path) -> Path:
    """
    Crea un ZIP con el contenido de source_dir.
    El ZIP contiene directamente android/ e ios/ sin carpeta contenedora extra.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(source_dir.rglob("*")):
            if file_path.is_file():
                arcname = file_path.relative_to(source_dir)
                zf.write(file_path, arcname)

    return output_path
