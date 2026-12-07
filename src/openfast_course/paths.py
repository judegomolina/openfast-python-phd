"""Rutas del curso para notebooks abiertos desde cualquier módulo."""
from pathlib import Path


def course_root():
    """Encuentra la raíz del curso a partir del directorio de trabajo."""
    current = Path.cwd()
    for directory in (current, *current.parents):
        if (directory / "_toc.yml").is_file() and (directory / "lessons").is_dir():
            return directory
    raise FileNotFoundError("Abre el notebook desde la raíz del curso o desde lessons/.")
