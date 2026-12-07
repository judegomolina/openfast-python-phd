"""Lectura y localización robusta de canales (si están habilitados)."""
from pathlib import Path

def read_openfast_output(path):
    from openfast_toolbox.io import FASTOutputFile
    path=Path(path)
    if not path.is_file():
        raise FileNotFoundError(path)
    return FASTOutputFile(str(path)).toDataFrame()

def find_channel(df, prefix):
    matches=[c for c in df.columns if c.split('_[')[0].lower() == prefix.lower()]
    if not matches:
        raise KeyError(f"Canal {prefix!r} no disponible; disponibles: {list(df.columns)[:30]}")
    return matches[0]
