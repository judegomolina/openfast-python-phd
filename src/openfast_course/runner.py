"""Interfaz básica para ejecutar OpenFAST como proceso externo."""
import os
from pathlib import Path
import shutil
import subprocess

def run_openfast(input_file, executable=None, timeout=600):
    """Ejecuta un input deck existente, preservando su cwd y propagando fallos."""
    input_file = Path(input_file).resolve()
    if not input_file.is_file():
        raise FileNotFoundError(f"No existe el archivo de entrada: {input_file}")
    exe = executable or os.environ.get("OPENFAST_EXE") or shutil.which("openfast")
    if not exe:
        raise FileNotFoundError("Configura OPENFAST_EXE o añade openfast al PATH")
    return subprocess.run([str(exe), input_file.name], cwd=input_file.parent,
                          text=True, capture_output=True, check=True, timeout=timeout)
