# Arquitectura recomendada

- Notebooks: explicación, experimentos y visualizaciones.
- `src/openfast_course/`: funciones testeables y reutilizables.
- `models/`: casos externos compatibles con una versión fija, no incluidos.
- `results/`: salida generada localmente, excluida de Git.
- `tests/`: pruebas sin ejecutable OpenFAST.

## Importante

Invocar OpenFAST mediante `subprocess` solo permite ejecutar casos completos; **no** introduce automáticamente un controlador Python en cada paso de simulación. El módulo 5 aborda la integración de controlador externo DLL/ROSCO o enlaces compatibles, que exige trabajo adicional.
