"""
Parte 2 - Inputs.py
Funciones de ingreso y validacion de datos.

Todas estas funciones vuelven a preguntar hasta obtener un dato valido. De esa
forma el programa nunca se rompe ante una entrada incorrecta del usuario.
Las validaciones reutilizan la algoritmia de cadenas de Funciones.py.
"""

import Funciones


def pedir_texto_solo_letras(mensaje, minimo_caracteres):
    """Pide un texto que tenga solo letras y espacios y un minimo de caracteres.
    Sirve para el nombre, el apellido y tambien para el texto a buscar."""
    while True:
        entrada = Funciones.limpiar(input(mensaje))
        if len(entrada) < minimo_caracteres:
            print("  Debe tener al menos", minimo_caracteres, "caracteres.")
        elif not Funciones.solo_letras_y_espacios(entrada):
            print("  Solo se permiten letras y espacios (sin numeros ni simbolos).")
        else:
            return entrada


def pedir_entero_en_rango(mensaje, minimo, maximo):
    """Pide un numero entero entre minimo y maximo."""
    while True:
        entrada = Funciones.limpiar(input(mensaje))
        if Funciones.cadena_es_entero(entrada):
            numero = int(entrada)
            if numero >= minimo and numero <= maximo:
                return numero
            else:
                print("  Debe ser un numero entre", minimo, "y", maximo, ".")
        else:
            print("  Debe ingresar un numero entero.")


def pedir_plan(mensaje):
    """Pide un plan valido (1991, 2003 o 2024)."""
    while True:
        entrada = Funciones.limpiar(input(mensaje))
        if Funciones.cadena_es_entero(entrada):
            numero = int(entrada)
            if numero in Funciones.PLANES_VALIDOS:
                return numero
        print("  Plan invalido. Opciones validas:", Funciones.PLANES_VALIDOS)


def pedir_nota_promedio(mensaje):
    """Pide la nota promedio: un numero (puede tener decimales) entre 6 y 10.
    Reutiliza Funciones.cadena_es_decimal para validar."""
    while True:
        entrada = Funciones.limpiar(input(mensaje))
        if Funciones.cadena_es_decimal(entrada):
            numero = float(entrada)
            if numero >= 6 and numero <= 10:
                return numero
            else:
                print("  La nota promedio debe estar entre 6 y 10.")
        else:
            print("  Debe ingresar un numero (por ejemplo 8 o 8.5).")


def pedir_confirmacion(mensaje):
    """Devuelve True si el usuario responde 's'/'si', False si responde 'n'/'no'."""
    while True:
        entrada = Funciones.a_minuscula(Funciones.limpiar(input(mensaje)))
        if entrada == "s" or entrada == "si":
            return True
        if entrada == "n" or entrada == "no":
            return False
        print("  Responda 's' (si) o 'n' (no).")


def cargar_alumno_manual(lista_alumnos):
    """Pide todos los datos de un alumno (menos el legajo), genera el legajo
    aleatorio y unico, y devuelve el diccionario armado.
    Todavia NO lo agrega a la lista: de eso se encarga el menu, despues de
    pedir confirmacion."""
    nombre = pedir_texto_solo_letras("Nombre: ", 3)
    apellido = pedir_texto_solo_letras("Apellido: ", 3)
    egreso = pedir_entero_en_rango("Anio de egreso (1991 a 2026): ", 1991, 2026)
    plan = pedir_plan("Plan (1991, 2003 o 2024): ")
    nota = pedir_nota_promedio("Nota promedio (6 a 10): ")
    legajo = Funciones.generar_legajo_unico(lista_alumnos)

    alumno = {}
    alumno["legajo"] = legajo
    alumno["nombre"] = nombre
    alumno["apellido"] = apellido
    alumno["egreso"] = egreso
    alumno["plan"] = plan
    alumno["nota_promedio"] = nota
    return alumno
