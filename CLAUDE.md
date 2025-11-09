# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Este es un proyecto Python de consola desarrollado en Eclipse con estructura modular. El proyecto sigue buenas prácticas de desarrollo con separación clara entre código fuente, tests y documentación.

## Comandos de Desarrollo

### Ejecutar el programa principal
```bash
python -m mi_proyecto.main
```

### Ejecutar todos los tests
```bash
python -m unittest discover tests
```

### Ejecutar un test específico
```bash
python -m unittest tests.test_main.TestSaludar.test_saludar_nombre_simple
```

### Instalar dependencias
```bash
pip install -r requirements.txt
```

## Arquitectura del Código

### Estructura del Proyecto
- **src/mi_proyecto/** - Código fuente del módulo principal
  - `main.py` - Contiene la lógica principal y funciones del programa
- **tests/** - Pruebas unitarias con unittest
  - Importan desde `mi_proyecto.main` (no desde `src.mi_proyecto`)
- **docs/** - Directorio para documentación (actualmente vacío)

### Convenciones de Código
- Tipo hints en las funciones (params y return types)
- Docstrings en formato Google (Args, Returns)
- Headers de archivo con fecha de creación y autor
- Tests con prints informativos durante ejecución (verbosity 2)

### Notas de Importación
Los tests importan directamente desde `mi_proyecto.main`, lo que requiere que el paquete esté en el PYTHONPATH. Si hay errores de importación, ejecutar desde el directorio raíz del proyecto.
