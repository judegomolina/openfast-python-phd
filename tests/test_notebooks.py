"""Comprueba el currículo y ejecuta los notebooks sin modelos externos."""
from pathlib import Path

import nbformat
from nbclient import NotebookClient
import pytest


ROOT = Path(__file__).resolve().parents[1]
LESSONS = sorted((ROOT / "lessons").glob("module_*/*.ipynb"))


def test_curriculum():
    assert [int(path.name[:2]) for path in LESSONS] == list(range(1, 25))
    for number, path in enumerate(LESSONS, start=1):
        assert path.parent.name == f"module_{(number - 1) // 4 + 1:02}"


@pytest.mark.parametrize("path", LESSONS, ids=lambda path: path.stem)
def test_notebook(path, tmp_path, monkeypatch):
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)

    # Ejecutar desde la carpeta de la lección, con resultados aislados.
    working_directory = tmp_path / path.parent.relative_to(ROOT)
    working_directory.mkdir(parents=True)
    (tmp_path / "_toc.yml").touch()
    monkeypatch.setenv("MPLBACKEND", "Agg")
    NotebookClient(notebook, kernel_name="python3", timeout=120).execute(
        cwd=str(working_directory)
    )
