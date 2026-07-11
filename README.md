# Analizador Léxico, Sintáctico y Semántico para Crystal

## Descripción del proyecto

Este proyecto consiste en el desarrollo de un conjunto de analizadores para un subconjunto del lenguaje de programación **Crystal**. El sistema permite procesar código fuente escrito en Crystal y analizarlo en tres etapas principales: análisis léxico, análisis sintáctico y análisis semántico.

El objetivo principal es identificar correctamente los componentes del lenguaje, verificar que la estructura del código cumpla con las reglas gramaticales definidas y detectar errores semánticos relacionados con tipos de datos y operaciones inválidas.

Este proyecto fue desarrollado como parte de la asignatura de **Lenguajes de Programación**.

## ¿Qué hace el proyecto?

El proyecto analiza archivos con código Crystal y realiza las siguientes fases:

## Requisitos

Para ejecutar este proyecto se necesita tener instalado:

* Python 3
* PLY

Instalación de PLY:

```bash
pip install ply
```

También se puede usar:

```bash
python -m pip install ply
```

Finalmente, instale las librerias necesarias:
```bash
pip install flask
python app.py
```
## Archivos principales

### lexer.py

Contiene la definición de tokens, palabras reservadas y reglas léxicas del lenguaje Crystal.

Este archivo se encarga de reconocer los elementos básicos del código fuente.

### parser.py

Contiene las reglas gramaticales del lenguaje.

Este archivo se encarga de validar la estructura sintáctica del código.

### syntax.py

Contiene la lógica relacionada con el análisis sintáctico y semántico, dependiendo de la organización del proyecto.

Aquí se pueden incluir reglas para validar tipos de datos, asignaciones y operaciones.

### algoritmos/

Carpeta que contiene archivos de prueba escritos en Crystal.

Estos archivos se usan para probar el funcionamiento de los analizadores.

### txt/

Carpeta donde se pueden guardar los resultados generados por el analizador, incluyendo tokens encontrados y errores detectados.
