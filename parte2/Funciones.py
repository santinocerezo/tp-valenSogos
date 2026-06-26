"""
Parte 2 - Funciones.py
Funciones logicas de resolucion del problema.

Contiene:
  - Algoritmia de cadenas hecha a mano (sin metodos de la clase str)
  - Funciones numericas propias (sin max(), min() ni sum())
  - Un algoritmo de ordenamiento (burbuja) adaptado a una lista de diccionarios
  - Funciones de busqueda y de filtrado
  - Generacion de un legajo aleatorio y unico

Restricciones de la consigna que se respetan aca:
  - NO se usan metodos de la clase str
  - NO se usan max(), min(), sum() (solo se permite len())
  - NO se usa comprension de listas, ni operadores ternarios, ni try/except
  - De las listas solo se usan los metodos vistos: append, remove, pop, index, copy
"""

import random

# Los unicos planes validos segun la consigna
PLANES_VALIDOS = [1991, 2003, 2024]


# ---------------------- ALGORITMIA DE CADENAS ----------------------

def es_digito(caracter):
    """True si el caracter es un digito del 0 al 9."""
    return caracter >= "0" and caracter <= "9"


def es_letra(caracter):
    """True si el caracter es una letra (incluye vocales con tilde y la enie)."""
    if caracter >= "a" and caracter <= "z":
        return True
    if caracter >= "A" and caracter <= "Z":
        return True
    letras_especiales = "áéíóúÁÉÍÓÚñÑüÜ"
    for letra in letras_especiales:
        if caracter == letra:
            return True
    return False


def a_minuscula(cadena):
    """Devuelve la cadena en minusculas usando la tabla ASCII.
    Es nuestro reemplazo de .lower(): si el caracter es una mayuscula de la
    A a la Z, le sumamos 32 a su codigo para obtener la minuscula."""
    resultado = ""
    for caracter in cadena:
        if caracter >= "A" and caracter <= "Z":
            resultado = resultado + chr(ord(caracter) + 32)
        else:
            resultado = resultado + caracter
    return resultado


def limpiar(cadena):
    """Quita espacios y saltos de linea del inicio y del final.
    Es nuestro reemplazo de .strip()."""
    inicio = 0
    fin = len(cadena) - 1
    while inicio <= fin and (cadena[inicio] == " " or cadena[inicio] == "\n" or cadena[inicio] == "\r" or cadena[inicio] == "\t"):
        inicio = inicio + 1
    while fin >= inicio and (cadena[fin] == " " or cadena[fin] == "\n" or cadena[fin] == "\r" or cadena[fin] == "\t"):
        fin = fin - 1
    resultado = ""
    indice = inicio
    while indice <= fin:
        resultado = resultado + cadena[indice]
        indice = indice + 1
    return resultado


def solo_letras_y_espacios(cadena):
    """True si la cadena tiene unicamente letras y espacios (sin numeros ni
    simbolos). Recorre caracter por caracter."""
    if len(cadena) == 0:
        return False
    for caracter in cadena:
        if not es_letra(caracter) and caracter != " ":
            return False
    return True


def cadena_es_entero(cadena):
    """True si toda la cadena representa un numero entero.
    Recorre caracter por caracter verificando que todos sean digitos."""
    if len(cadena) == 0:
        return False
    indice = 0
    if cadena[0] == "-":
        if len(cadena) == 1:
            return False
        indice = 1
    while indice < len(cadena):
        if not es_digito(cadena[indice]):
            return False
        indice = indice + 1
    return True


def cadena_es_decimal(cadena):
    """True si la cadena es un numero entero o con UN punto decimal
    (por ejemplo '8' o '8.5'). Se usa para validar la nota promedio."""
    if len(cadena) == 0:
        return False
    indice = 0
    cantidad_puntos = 0
    hay_digito = False
    while indice < len(cadena):
        caracter = cadena[indice]
        if caracter == ".":
            cantidad_puntos = cantidad_puntos + 1
        elif es_digito(caracter):
            hay_digito = True
        else:
            return False
        indice = indice + 1
    if cantidad_puntos > 1:
        return False
    return hay_digito


def contiene_subcadena(texto, patron):
    """True si 'patron' aparece dentro de 'texto'. Busqueda hecha a mano,
    comparando caracter por caracter (reemplaza a 'patron in texto' / .find())."""
    largo_texto = len(texto)
    largo_patron = len(patron)
    if largo_patron == 0:
        return False
    if largo_patron > largo_texto:
        return False
    inicio = 0
    while inicio <= largo_texto - largo_patron:
        posicion = 0
        while posicion < largo_patron and texto[inicio + posicion] == patron[posicion]:
            posicion = posicion + 1
        if posicion == largo_patron:
            return True
        inicio = inicio + 1
    return False


# ---------------------- FUNCIONES NUMERICAS (sin sum/max/min) ----------------------

def sumar_lista(lista):
    """Suma todos los valores de una lista (reemplaza a sum())."""
    total = 0
    for valor in lista:
        total = total + valor
    return total


def promedio_lista(lista):
    """Promedio de una lista de numeros."""
    if len(lista) == 0:
        return 0
    return sumar_lista(lista) / len(lista)


# ---------------------- ORDENAMIENTO (BURBUJA) ----------------------

def ordenar_por_promedio_desc(lista_alumnos):
    """Ordena una lista de diccionarios de MAYOR a MENOR segun 'nota_promedio'.
    Usa el algoritmo de la burbuja visto en clase, adaptado para diccionarios.
    Trabaja sobre una COPIA para no modificar la lista original."""
    copia = lista_alumnos.copy()
    cantidad = len(copia)
    i = 0
    while i < cantidad - 1:
        j = 0
        while j < cantidad - 1 - i:
            if copia[j]["nota_promedio"] < copia[j + 1]["nota_promedio"]:
                # intercambiamos los dos diccionarios de lugar
                auxiliar = copia[j]
                copia[j] = copia[j + 1]
                copia[j + 1] = auxiliar
            j = j + 1
        i = i + 1
    return copia


# ---------------------- FILTROS Y BUSQUEDAS ----------------------

def filtrar_por_plan(lista_alumnos, plan):
    """Devuelve una lista nueva con los alumnos del plan indicado."""
    resultado = []
    for alumno in lista_alumnos:
        if alumno["plan"] == plan:
            resultado.append(alumno)
    return resultado


def filtrar_egreso_anterior_a(lista_alumnos, anio):
    """Devuelve los alumnos cuyo anio de egreso es anterior al indicado."""
    resultado = []
    for alumno in lista_alumnos:
        if alumno["egreso"] < anio:
            resultado.append(alumno)
    return resultado


def buscar_por_nombre_o_apellido(lista_alumnos, texto):
    """Busca alumnos cuyo nombre O apellido contengan 'texto'.
    La busqueda no distingue mayusculas de minusculas y admite coincidencias
    parciales (ej: 'fer' encuentra 'Fernandez' y 'Fernando').
    Reutiliza a_minuscula() y contiene_subcadena()."""
    patron = a_minuscula(texto)
    resultado = []
    for alumno in lista_alumnos:
        nombre = a_minuscula(alumno["nombre"])
        apellido = a_minuscula(alumno["apellido"])
        if contiene_subcadena(nombre, patron) or contiene_subcadena(apellido, patron):
            resultado.append(alumno)
    return resultado


def alumnos_salon_de_la_fama(lista_alumnos):
    """Devuelve los alumnos con promedio >= 9, ya ordenados de mayor a menor.
    Reutiliza ordenar_por_promedio_desc()."""
    seleccionados = []
    for alumno in lista_alumnos:
        if alumno["nota_promedio"] >= 9:
            seleccionados.append(alumno)
    return ordenar_por_promedio_desc(seleccionados)


def promedio_general(lista_alumnos):
    """Promedio de las notas promedio de una lista de alumnos.
    Reutiliza promedio_lista()."""
    notas = []
    for alumno in lista_alumnos:
        notas.append(alumno["nota_promedio"])
    return promedio_lista(notas)


# ---------------------- LEGAJO ALEATORIO Y UNICO ----------------------

def legajo_existe(lista_alumnos, legajo):
    """True si ya hay un alumno con ese legajo en la lista."""
    for alumno in lista_alumnos:
        if alumno["legajo"] == legajo:
            return True
    return False


def generar_legajo_unico(lista_alumnos):
    """Genera un legajo aleatorio de 6 cifras (100000 a 999999) que no se
    repita con ninguno de los ya cargados."""
    legajo = random.randint(100000, 999999)
    while legajo_existe(lista_alumnos, legajo):
        legajo = random.randint(100000, 999999)
    return legajo
