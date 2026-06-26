"""
Parte 2 - Archivos.py
Funciones para guardar y leer el archivo JSON.

Aca SI se usa el modulo json (es uno de los temas evaluados de esta parte).
No se usa try/except: para evitar que el programa se rompa si el archivo no
existe, primero lo abrimos en modo "a" (append), que lo crea vacio si hace
falta y no borra nada si ya existia.
"""

import json
import Funciones

NOMBRE_JSON = "alumnos.json"


def cargar_alumnos(nombre_archivo):
    """Lee la lista de alumnos desde el archivo JSON y la devuelve.
    Devuelve None si el archivo esta vacio (o recien fue creado vacio)."""
    # nos aseguramos de que el archivo exista (sin try/except)
    preparar = open(nombre_archivo, "a", encoding="utf-8")
    preparar.close()

    archivo = open(nombre_archivo, "r", encoding="utf-8")
    contenido = archivo.read()
    archivo.close()

    contenido = Funciones.limpiar(contenido)
    if len(contenido) == 0:
        return None

    lista = json.loads(contenido)
    return lista


def guardar_alumnos(lista_alumnos, nombre_archivo):
    """Guarda la lista de alumnos en el archivo JSON, sobreescribiendo el
    contenido anterior (modo 'w'). Devuelve True si lo guardo."""
    archivo = open(nombre_archivo, "w", encoding="utf-8")
    json.dump(lista_alumnos, archivo, ensure_ascii=False, indent=4)
    archivo.close()
    return True
