"""
Parte 1 - Matrices y archivos CSV
Materia: Programacion I

Este modulo agrupa todas las funciones del programa:
  - Algoritmia de cadenas hecha a mano (sin metodos de la clase str)
  - Lectura y escritura del archivo CSV de forma manual
  - Funciones logicas que resuelven cada opcion del menu

Restricciones de la consigna que se respetan aca:
  - NO se usa el modulo csv, ni csv.reader(), ni csv.writer()
  - NO se usan metodos de la clase str (.split(), .strip(), .upper(), .isdigit()...)
  - NO se usan max(), min() ni sum() (se implementan a mano)
"""

from datetime import datetime

# Cantidades fijas que pide la consigna
CANTIDAD_ALUMNOS = 7
CANTIDAD_TRIMESTRES = 3


# ----------------------------------------------------------------------
# ALGORITMIA DE CADENAS (reemplazos de los metodos de str que no podemos usar)
# ----------------------------------------------------------------------

def es_digito(caracter):
    """Devuelve True si el caracter es un digito del 0 al 9."""
    return caracter >= "0" and caracter <= "9"


def cadena_es_entero(cadena):
    """Devuelve True si toda la cadena representa un numero entero.
    Recorre caracter por caracter verificando que todos sean digitos."""
    if len(cadena) == 0:
        return False
    indice = 0
    # permitimos un signo menos al principio
    if cadena[0] == "-":
        if len(cadena) == 1:
            return False
        indice = 1
    while indice < len(cadena):
        if not es_digito(cadena[indice]):
            return False
        indice = indice + 1
    return True


def limpiar(cadena):
    """Quita espacios, tabulaciones y saltos de linea del inicio y del final.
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


def separar_por_coma(linea):
    """Separa una linea usando la coma como separador y devuelve una lista de
    partes. Es nuestro reemplazo de .split(',')."""
    partes = []
    actual = ""
    for caracter in linea:
        if caracter == ",":
            partes.append(actual)
            actual = ""
        else:
            actual = actual + caracter
    partes.append(actual)
    return partes


# ----------------------------------------------------------------------
# FUNCIONES NUMERICAS (reemplazos de sum(), max() y min())
# ----------------------------------------------------------------------

def sumar_lista(lista):
    """Suma todos los valores de una lista (reemplaza a sum())."""
    total = 0
    for valor in lista:
        total = total + valor
    return total


def promedio_lista(lista):
    """Calcula el promedio de una lista de numeros."""
    if len(lista) == 0:
        return 0
    return sumar_lista(lista) / len(lista)


# ----------------------------------------------------------------------
# LECTURA Y ESCRITURA DEL ARCHIVO CSV (de forma manual)
# ----------------------------------------------------------------------

def cargar_matriz_desde_csv(nombre_archivo):
    """Lee el archivo CSV linea por linea y arma la matriz de notas.

    Como NO podemos usar el modulo csv, hacemos todo a mano:
      1) abrimos el archivo en modo "a" para asegurarnos de que exista
         (si no existe lo crea vacio y NO borra nada si ya existia),
      2) lo volvemos a abrir en modo lectura,
      3) leemos linea por linea,
      4) separamos cada linea por comas con nuestra propia funcion,
      5) convertimos cada parte a entero.

    Devuelve la matriz (lista de listas de enteros) o None si no hay datos.
    """
    preparar = open(nombre_archivo, "a", encoding="utf-8")
    preparar.close()

    archivo = open(nombre_archivo, "r", encoding="utf-8")
    matriz = []
    for linea in archivo:
        linea = limpiar(linea)
        if len(linea) > 0:
            partes = separar_por_coma(linea)
            fila = []
            for parte in partes:
                parte = limpiar(parte)
                # solo convertimos a entero lo que realmente es un numero;
                # asi, si el archivo tuviera un encabezado de texto, se ignora
                if cadena_es_entero(parte):
                    fila.append(int(parte))
            if len(fila) > 0:
                matriz.append(fila)
    archivo.close()

    if len(matriz) == 0:
        return None
    return matriz


def completar_dos_digitos(numero):
    """Convierte un numero a texto de 2 digitos (ej: 5 -> '05')."""
    texto = str(numero)
    if len(texto) == 1:
        texto = "0" + texto
    return texto


def nombre_archivo_con_fecha():
    """Devuelve un nombre de archivo con la fecha actual, por ejemplo
    '25-06-2026.csv'. Para obtener la fecha usamos el modulo datetime."""
    hoy = datetime.now()
    dia = completar_dos_digitos(hoy.day)
    mes = completar_dos_digitos(hoy.month)
    anio = str(hoy.year)
    return dia + "-" + mes + "-" + anio + ".csv"


def guardar_matriz_en_csv(matriz, nombre_archivo):
    """Guarda la matriz en un archivo CSV escribiendo manualmente cada linea
    (sin usar csv.writer). Cada fila queda como 'nota1,nota2,nota3'."""
    archivo = open(nombre_archivo, "w", encoding="utf-8")
    for fila in matriz:
        linea = ""
        indice = 0
        while indice < len(fila):
            linea = linea + str(fila[indice])
            if indice < len(fila) - 1:
                linea = linea + ","
            indice = indice + 1
        archivo.write(linea + "\n")
    archivo.close()
    return True


# ----------------------------------------------------------------------
# FUNCIONES LOGICAS DEL MENU
# ----------------------------------------------------------------------

def tiene_nota_menor_a(fila_notas, limite):
    """Devuelve True si el alumno tiene al menos una nota menor al limite."""
    for nota in fila_notas:
        if nota < limite:
            return True
    return False


def alumnos_con_nota_menor_a(matriz, limite):
    """Devuelve una lista con los numeros de alumno (empezando en 1) que
    tienen al menos una nota menor al limite. Reutiliza tiene_nota_menor_a."""
    resultado = []
    indice = 0
    while indice < len(matriz):
        if tiene_nota_menor_a(matriz[indice], limite):
            resultado.append(indice + 1)
        indice = indice + 1
    return resultado


def contar_aprobados(matriz):
    """Cuenta cuantos alumnos estan aprobados.
    Criterio: un alumno esta aprobado si NINGUNA de sus notas es menor a 7
    (es el complemento de la opcion 2 'desaprobados')."""
    aprobados = 0
    for fila in matriz:
        if not tiene_nota_menor_a(fila, 7):
            aprobados = aprobados + 1
    return aprobados


def promedios_por_trimestre(matriz):
    """Devuelve una lista con el promedio de cada trimestre (cada columna)."""
    promedios = []
    cantidad_columnas = len(matriz[0])
    columna = 0
    while columna < cantidad_columnas:
        notas_columna = []
        fila = 0
        while fila < len(matriz):
            notas_columna.append(matriz[fila][columna])
            fila = fila + 1
        promedios.append(promedio_lista(notas_columna))
        columna = columna + 1
    return promedios


def mejores_trimestres(matriz):
    """Devuelve (mejores, mayor, promedios):
      - mejores: lista con el/los numero(s) de trimestre de mejor promedio,
      - mayor: ese promedio,
      - promedios: el promedio de cada trimestre.
    Contempla empates: por eso 'mejores' es una lista."""
    promedios = promedios_por_trimestre(matriz)

    # buscamos el mayor promedio SIN usar max()
    mayor = promedios[0]
    indice = 1
    while indice < len(promedios):
        if promedios[indice] > mayor:
            mayor = promedios[indice]
        indice = indice + 1

    # juntamos todos los trimestres que tengan ese promedio (empates)
    mejores = []
    indice = 0
    while indice < len(promedios):
        if promedios[indice] == mayor:
            mejores.append(indice + 1)
        indice = indice + 1

    return mejores, mayor, promedios
