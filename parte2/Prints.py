"""
Parte 2 - Prints.py
Funciones cuya unica responsabilidad es mostrar informacion por pantalla.
Por eso son las unicas funciones que NO devuelven un valor.
"""


def mostrar_menu():
    print()
    print("===== SISTEMA DE EGRESADOS - UTN FRA =====")
    print("1. Cargar alumnos")
    print("2. Mostrar egresados por plan")
    print("3. Mostrar egresados anteriores al anio 2000")
    print("4. Buscar alumno por nombre o apellido")
    print("5. Salon de la fama (promedio >= 9)")
    print("6. Salir")


def mostrar_alumno(alumno):
    """Muestra los datos de un alumno en una sola linea."""
    print("  Legajo:", alumno["legajo"],
          "| Apellido:", alumno["apellido"],
          "| Nombre:", alumno["nombre"],
          "| Egreso:", alumno["egreso"],
          "| Plan:", alumno["plan"],
          "| Promedio:", alumno["nota_promedio"])


def mostrar_lista_alumnos(lista_alumnos):
    """Muestra todos los alumnos de una lista. Reutiliza mostrar_alumno()."""
    for alumno in lista_alumnos:
        mostrar_alumno(alumno)


def mensaje(texto):
    """Muestra un mensaje simple por pantalla."""
    print(texto)
