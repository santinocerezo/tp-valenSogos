# Respuestas teóricas (Parte 1 - Defensa)

Estas son guías para responder con tus propias palabras en el video.
La idea es que entiendas el concepto, no que las leas de memoria.

## 1. ¿Para qué sirve el modo de apertura de un archivo?

El modo de apertura le dice a Python **qué vamos a hacer con el archivo** cuando
lo abrimos con `open()`: si lo vamos a leer, a escribir desde cero, o a agregar
contenido al final. Según el modo, Python decide si el archivo se puede leer o
escribir, si lo crea en caso de no existir y si borra o conserva el contenido
que ya tenía. Elegir bien el modo evita borrar datos por accidente.

## 2. ¿Qué diferencias existen entre "r", "w" y "a"?

- **"r" (read / lectura):** abre el archivo solo para leer. El archivo **tiene
  que existir**; si no existe, da error. No modifica el contenido.
- **"w" (write / escritura):** abre el archivo para escribir. Si no existe, lo
  **crea**; y si existe, **borra todo** su contenido anterior y empieza de cero.
- **"a" (append / agregar):** abre el archivo para escribir **al final**, sin
  borrar lo que ya había. Si no existe, lo crea vacío.

En este trabajo uso `"a"` justo antes de leer para **asegurarme de que el
archivo exista** sin borrar nada, `"r"` para leer los datos, y `"w"` para
guardar (sobreescribir) los resultados.

## 3. ¿Es importante cerrar un archivo? Justificar.

Sí. Cerrar el archivo con `.close()` es importante porque:
- **Se guardan realmente los datos:** al escribir, Python a veces mantiene la
  información en un buffer (memoria temporal). Al cerrar, se vuelca todo al disco.
- **Se libera el recurso:** el sistema operativo deja de tener el archivo
  ocupado, y otros programas (o el mismo) pueden volver a usarlo.
- **Se evitan errores y archivos corruptos** si el programa sigue ejecutándose
  o termina.

## 4. ¿Qué es el puntero de un archivo (la posición)?

Es una marca interna que indica **en qué parte del archivo estamos parados**.
Cuando abrimos el archivo, el puntero está al principio (posición 0). Cada vez
que leemos o escribimos, el puntero **avanza** automáticamente hacia adelante.
Por ejemplo, cuando leo el archivo línea por línea, el puntero va bajando de una
línea a la siguiente hasta llegar al final. Es como el cursor que marca por
dónde voy leyendo o escribiendo.
