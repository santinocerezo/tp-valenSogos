# Segundo Parcial - Programación I

Trabajo dividido en dos partes, cada una en su carpeta. Todo está hecho en
Python, sin librerías externas más allá de las vistas en clase.

## Estructura del repositorio

```
parte1/                 -> Matrices y archivos CSV (aprobación)
  funciones.py            funciones de cadenas, CSV manual y lógica
  main.py                 menú de opciones (se ejecuta este)
  notas.csv               datos de ejemplo (7 alumnos x 3 trimestres)

parte2/                 -> Listas de diccionarios y JSON (promoción)
  Main.py                 archivo principal (se ejecuta este)
  Menu.py                 menú con la lógica del programa
  Funciones.py            cadenas, ordenamiento, búsqueda y filtros
  Inputs.py               ingreso y validación de datos
  Archivos.py             leer y guardar el JSON
  Prints.py               mostrar información por pantalla
  alumnos.json            datos de ejemplo

RESPUESTAS_DEFENSA.md   -> respuestas a las preguntas teóricas del parcial
```

## Cómo ejecutar

**Parte 1**
```
cd parte1
python main.py
```

**Parte 2**
```
cd parte2
python Main.py
```

## Sobre los archivos de datos

`parte1/notas.csv` y `parte2/alumnos.json` son archivos de ejemplo con el
formato esperado para que el programa funcione de entrada. Si la cátedra provee
los archivos oficiales, basta con reemplazarlos respetando el mismo formato:

- `notas.csv`: una línea por alumno, con sus 3 notas separadas por coma
  (ej: `8,7,9`). El lector ignora una línea de encabezado si la hubiera.
- `alumnos.json`: una lista de diccionarios con las claves `legajo`, `nombre`,
  `apellido`, `egreso`, `plan` y `nota_promedio`.

## Restricciones de la consigna que se respetan

- No se usa el módulo `csv` ni `csv.reader()` / `csv.writer()`: el CSV se lee y
  se escribe a mano, línea por línea, separando por coma con una función propia.
- No se usa ningún método de la clase `str`: las validaciones y el manejo de
  cadenas (pasar a minúscula, recortar espacios, buscar subcadenas, separar por
  coma, etc.) se hicieron con algoritmia de cadenas propia.
- No se usan `max()`, `min()` ni `sum()`: se implementaron funciones propias.
- En la Parte 2 no se usa comprensión de listas, ni operadores ternarios, ni
  `try/except`, y de las listas solo se usan `append()`, `pop()`, `copy()`,
  `remove()` e `index()`.
- El menú no deja consultar/filtrar/ordenar sin haber cargado los datos antes.
- Se reutilizan funciones (por ejemplo, el ordenamiento del salón de la fama y
  el promedio general reutilizan las mismas funciones base).

## Criterio aclarado (Parte 1)

Para el porcentaje de aprobados, se considera **aprobado** al alumno que no
tiene ninguna nota menor a 7 (es el complemento de "desaprobados" de la opción 2,
para que ambas opciones sean coherentes entre sí).
