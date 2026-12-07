# OpenFAST con Python — Curso práctico de doctorado

**24 lecciones · 6 módulos · ~18 horas guiadas · Español**

Enfoque: simulación aero-servo-elástica, automatización, identificación ARX/NN, MPC y evaluación de cargas mecánicas de aerogeneradores.

> Estado: **material didáctico v0.1**. Incluye 24 notebooks con teoría inicial, actividades, código y reflexión; **no** es una implementación lista de MPC conectado a OpenFAST. Las lecciones 17–20 requieren trabajo específico de integración. Algunos ejercicios utilizan señales sintéticas etiquetadas; los resultados no representan simulaciones OpenFAST hasta que se ejecute un modelo real.

## Formato y organización

Se usa un enfoque híbrido: los **notebooks** son el aula, la librería `src/` contiene funciones reutilizables con tests y `docs/` documenta el protocolo de experimentos. La configuración de Jupyter Book conserva el orden de los seis módulos y permite construir el sitio localmente.

## Inicio rápido

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e '.[lessons]'
python -m ipykernel install --user --name openfast-phd --display-name "OpenFAST PhD"
jupyter lab
```

Instala el ejecutable OpenFAST **por separado**, verifica su versión y define `OPENFAST_EXE` con la ruta completa, o añádelo al PATH. Descarga un *input deck* oficial y compatible. Los binarios precompilados están documentados en la guía oficial; disponibilidad depende del sistema operativo.

La lección 04 necesita OpenFAST Toolbox para leer salidas reales. Instálalo en el mismo entorno desde su [repositorio oficial](https://github.com/OpenFAST/openfast_toolbox):

```bash
python -m pip install 'openfast_toolbox @ git+https://github.com/OpenFAST/openfast_toolbox.git'
```

## Ejecución y validación

- **Ejemplos de Python.** Ejecuta las celdas en orden desde JupyterLab. Los diagnósticos, datos sintéticos, cálculos didácticos, problemas de optimización académicos y plantillas se ejecutan sin el binario OpenFAST.
- **Ejercicios con modelos reales.** Las lecciones 02–04 y 10 incluyen actividades con archivos de entrada, salidas o configuraciones reales. Por ejemplo, las lecciones 03 y 04 usan `models/mi_caso/Main.fst` y `models/mi_caso/Main.outb`. Ajusta ambas rutas a tu caso y habilita la salida binaria donde corresponda.
- **Integración y campañas.** Para probar ROSCO o MPC en lazo cerrado y obtener métricas de simulación necesitas modelos compatibles, los controladores y su interfaz. Las simulaciones con OpenFAST y la integración de MPC quedan pendientes de validación.

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

GitHub Actions ejecuta las pruebas del paquete, comprueba la estructura de los 24 notebooks y ejecuta sus celdas en directorios temporales sin modelos externos. La verificación incluye la optimización académica de la lección 18.

## Jupyter Book

```bash
python -m pip install -e '.[book]'
jupyter-book build . --warningiserror
```

Abre `_build/html/index.html` para revisar el sitio local. El libro se construye con la ejecución de celdas desactivada.

## Currículo

| Módulo | Lecciones | Resultado |
|---|---|---|
| 1. Fundamentos | 01–04 | Primera ejecución y gráficos |
| 2. Física/automatización | 05–08 | Campañas paramétricas |
| 3. Baseline | 09–12 | Métricas y comparación |
| 4. Identificación | 13–16 | ARX y modelo neuronal |
| 5. MPC | 17–20 | Arquitectura de integración y prueba guiada |
| 6. Investigación | 21–24 | Fatiga, Pareto y campaña final |

El [índice de lecciones](COURSE_INDEX.md) enlaza los 24 notebooks. Duración nominal por lección: 30–60 min; las campañas y el desarrollo de interfaces pueden llevar considerablemente más.

## Fuentes oficiales

- [OpenFAST: documentación](https://openfast.readthedocs.io/en/main/)
- [OpenFAST: releases](https://github.com/OpenFAST/openfast/releases)
- [OpenFAST Toolbox](https://github.com/OpenFAST/openfast_toolbox)
- [ROSCO](https://rosco.readthedocs.io/en/latest/)

## Reproducibilidad y atribución

Ejemplos y redacción del curso son originales. Se enlazan recursos de terceros, sin redistribuir sus modelos ni código con licencias distintas. Para publicar resultados científicos: especificar versiones, archivos y validaciones, y contrastar afirmaciones con la documentación y literatura primaria.
