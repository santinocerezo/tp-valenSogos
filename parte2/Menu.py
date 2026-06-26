"""
Parte 2 - Menu.py
Menu de opciones con toda la logica del programa.

Conecta los demas modulos:
  - Inputs  -> pedir y validar datos
  - Funciones -> resolver (filtrar, buscar, ordenar...)
  - Archivos -> leer / guardar el JSON
  - Prints  -> mostrar resultados

Regla importante: no se puede usar las opciones 2 a 5 sin haber cargado
alumnos antes. Casi todas las funciones devuelven un booleano que indica si
la operacion encontro/realizo algo.
"""

import Funciones
import Archivos
import Inputs
import Prints


def vaciar_lista(lista):
    """Quita todos los elementos de la lista usando pop() (metodo permitido).
    Lo usamos para 'sobreescribir' la lista al cargar desde el archivo."""
    while len(lista) > 0:
        lista.pop()


def opcion_cargar_alumnos(lista_alumnos):
    """Opcion 1. Permite cargar desde el archivo o de forma manual.
    Devuelve True si quedaron datos cargados en la lista."""
    print()
    print("Tipo de carga:")
    print("  1. Cargar desde el archivo", Archivos.NOMBRE_JSON)
    print("  2. Carga manual de un alumno")
    tipo = Inputs.pedir_entero_en_rango("Elija el tipo de carga: ", 1, 2)

    if tipo == 1:
        datos = Archivos.cargar_alumnos(Archivos.NOMBRE_JSON)
        if datos is None:
            Prints.mensaje("No se pudo cargar: el archivo no existe o esta vacio.")
            return False
        # decidimos sobreescribir la lista con los datos del archivo
        vaciar_lista(lista_alumnos)
        for alumno in datos:
            lista_alumnos.append(alumno)
        Prints.mensaje("Se cargaron " + str(len(lista_alumnos)) + " alumnos desde el archivo.")
        return True
    else:
        alumno = Inputs.cargar_alumno_manual(lista_alumnos)
        print()
        Prints.mensaje("Estos son los datos del alumno (legajo generado automaticamente):")
        Prints.mostrar_alumno(alumno)
        if Inputs.pedir_confirmacion("Confirma agregar este alumno? (s/n): "):
            lista_alumnos.append(alumno)
            Prints.mensaje("Alumno agregado correctamente.")
            return True
        else:
            Prints.mensaje("Carga cancelada. El alumno no se agrego.")
            return False


def opcion_mostrar_por_plan(lista_alumnos):
    """Opcion 2. Muestra los egresados de un plan elegido."""
    plan = Inputs.pedir_plan("Plan a mostrar (1991, 2003 o 2024): ")
    encontrados = Funciones.filtrar_por_plan(lista_alumnos, plan)
    print()
    if len(encontrados) == 0:
        Prints.mensaje("No hay alumnos recibidos del plan " + str(plan) + " todavia.")
        return False
    Prints.mensaje("Egresados del plan " + str(plan) + ":")
    Prints.mostrar_lista_alumnos(encontrados)
    return True


def opcion_anteriores_a_2000(lista_alumnos):
    """Opcion 3. Muestra los egresados anteriores al anio 2000 y su promedio
    general."""
    encontrados = Funciones.filtrar_egreso_anterior_a(lista_alumnos, 2000)
    print()
    if len(encontrados) == 0:
        Prints.mensaje("No hay egresados anteriores al anio 2000.")
        return False
    Prints.mensaje("Egresados anteriores al anio 2000:")
    Prints.mostrar_lista_alumnos(encontrados)
    promedio = Funciones.promedio_general(encontrados)
    Prints.mensaje("Nota promedio general de estos egresados: " + str(round(promedio, 2)))
    return True


def opcion_buscar(lista_alumnos):
    """Opcion 4. Busqueda avanzada por nombre o apellido (parcial, sin
    distinguir mayusculas)."""
    texto = Inputs.pedir_texto_solo_letras("Ingrese nombre o apellido a buscar (min 3 letras): ", 3)
    encontrados = Funciones.buscar_por_nombre_o_apellido(lista_alumnos, texto)
    print()
    if len(encontrados) == 0:
        Prints.mensaje("No se encontraron alumnos que coincidan con '" + texto + "'.")
        return False
    Prints.mensaje("Se encontraron " + str(len(encontrados)) + " alumno(s):")
    Prints.mostrar_lista_alumnos(encontrados)
    return True


def opcion_salon_de_la_fama(lista_alumnos):
    """Opcion 5. Muestra los alumnos con promedio >= 9, ordenados de mayor a
    menor."""
    destacados = Funciones.alumnos_salon_de_la_fama(lista_alumnos)
    print()
    if len(destacados) == 0:
        Prints.mensaje("Error: no hay alumnos con promedio mayor o igual a 9.")
        return False
    Prints.mensaje("SALON DE LA FAMA (promedio >= 9, de mayor a menor):")
    Prints.mostrar_lista_alumnos(destacados)
    return True


def ejecutar_menu():
    """Bucle principal del programa."""
    lista_alumnos = []
    datos_cargados = False

    salir = False
    while not salir:
        Prints.mostrar_menu()
        opcion = Inputs.pedir_entero_en_rango("Elija una opcion: ", 1, 6)

        if opcion == 1:
            if opcion_cargar_alumnos(lista_alumnos):
                datos_cargados = True

        elif opcion >= 2 and opcion <= 5:
            # estas opciones requieren tener alumnos cargados
            if not datos_cargados or len(lista_alumnos) == 0:
                print()
                Prints.mensaje("Primero debe cargar alumnos (opcion 1).")
            else:
                if opcion == 2:
                    opcion_mostrar_por_plan(lista_alumnos)
                elif opcion == 3:
                    opcion_anteriores_a_2000(lista_alumnos)
                elif opcion == 4:
                    opcion_buscar(lista_alumnos)
                elif opcion == 5:
                    opcion_salon_de_la_fama(lista_alumnos)

        elif opcion == 6:
            # antes de salir, actualizamos el archivo json con los datos actuales
            if datos_cargados and len(lista_alumnos) > 0:
                Archivos.guardar_alumnos(lista_alumnos, Archivos.NOMBRE_JSON)
                Prints.mensaje("Datos guardados en " + Archivos.NOMBRE_JSON)
            Prints.mensaje("Programa finalizado.")
            salir = True
