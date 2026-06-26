"""
Parte 1 - Programa principal (menu de opciones)
Materia: Programacion I

Para ejecutar, pararse en la carpeta parte1 y correr:
    python main.py

Reglas del menu:
  - No se puede usar las opciones 2 a 5 sin haber cargado los datos antes.
  - Al salir, si los datos se cargaron MANUALMENTE, se guardan en un CSV
    cuyo nombre contiene la fecha actual (ej: 25-06-2026.csv).
"""

import funciones

NOMBRE_CSV = "notas.csv"


def mostrar_menu():
    print()
    print("===== NOTAS DE MATEMATICA =====")
    print("1. Cargar notas")
    print("2. Mostrar alumnos desaprobados")
    print("3. Mostrar alumnos con aplazos")
    print("4. Mostrar porcentaje de aprobados y desaprobados")
    print("5. Mostrar el trimestre con mejor promedio")
    print("6. Salir")


def pedir_entero_en_rango(mensaje, minimo, maximo):
    """Pide un numero entero entre minimo y maximo. Vuelve a preguntar hasta
    que la entrada sea valida, asi el programa nunca se rompe."""
    while True:
        entrada = funciones.limpiar(input(mensaje))
        if funciones.cadena_es_entero(entrada):
            numero = int(entrada)
            if numero >= minimo and numero <= maximo:
                return numero
        print("  Entrada invalida. Ingrese un numero entre", minimo, "y", maximo, ".")


def cargar_secuencial():
    """Carga manual: pide las notas de los 7 alumnos en los 3 trimestres.
    Cada nota se valida entre 1 y 10."""
    matriz = []
    alumno = 0
    while alumno < funciones.CANTIDAD_ALUMNOS:
        print()
        print("--- Alumno", alumno + 1, "---")
        fila = []
        trimestre = 0
        while trimestre < funciones.CANTIDAD_TRIMESTRES:
            mensaje = "  Nota del trimestre " + str(trimestre + 1) + " (1 a 10): "
            nota = pedir_entero_en_rango(mensaje, 1, 10)
            fila.append(nota)
            trimestre = trimestre + 1
        matriz.append(fila)
        alumno = alumno + 1
    print()
    print("Carga manual completada correctamente.")
    return matriz


def cargar_desde_archivo():
    """Carga las notas leyendo el archivo notas.csv. Devuelve la matriz o
    None si el archivo no existe o no tiene datos validos."""
    matriz = funciones.cargar_matriz_desde_csv(NOMBRE_CSV)
    if matriz is None:
        print("No se encontraron datos en el archivo", NOMBRE_CSV)
        return None
    print("Se cargaron", len(matriz), "alumnos desde el archivo", NOMBRE_CSV)
    return matriz


def mostrar_alumnos_menor_a(matriz, limite, descripcion):
    """Muestra los alumnos que tienen alguna nota menor al limite."""
    alumnos = funciones.alumnos_con_nota_menor_a(matriz, limite)
    print()
    print("Alumnos " + descripcion + ":")
    if len(alumnos) == 0:
        print("  No hay alumnos en esta situacion.")
    else:
        for numero in alumnos:
            print("  Alumno", numero, "-> notas:", matriz[numero - 1])


def mostrar_porcentajes(matriz):
    """Muestra el porcentaje de aprobados y de desaprobados."""
    total = len(matriz)
    aprobados = funciones.contar_aprobados(matriz)
    desaprobados = total - aprobados
    porcentaje_aprobados = aprobados * 100 / total
    porcentaje_desaprobados = desaprobados * 100 / total
    print()
    print("Total de alumnos:", total)
    print("Aprobados:", aprobados, "->", round(porcentaje_aprobados, 2), "%")
    print("Desaprobados:", desaprobados, "->", round(porcentaje_desaprobados, 2), "%")


def mostrar_mejor_trimestre(matriz):
    """Muestra el promedio de cada trimestre y cual fue el mejor (con empates)."""
    mejores, mayor, promedios = funciones.mejores_trimestres(matriz)
    print()
    print("Promedio de cada trimestre:")
    indice = 0
    while indice < len(promedios):
        print("  Trimestre", indice + 1, "->", round(promedios[indice], 2))
        indice = indice + 1
    if len(mejores) == 1:
        print("El trimestre con mejor promedio es el", mejores[0], "con", round(mayor, 2))
    else:
        print("Hay empate. Mejor promedio (", round(mayor, 2), ") en los trimestres:", mejores)


def main():
    matriz = []
    datos_cargados = False
    origen = ""  # puede ser "manual" o "archivo"

    salir = False
    while not salir:
        mostrar_menu()
        opcion = pedir_entero_en_rango("Elija una opcion: ", 1, 6)

        if opcion == 1:
            print()
            print("Tipo de carga:")
            print("  1. Carga manual (secuencial)")
            print("  2. Carga desde el archivo CSV")
            tipo = pedir_entero_en_rango("Elija el tipo de carga: ", 1, 2)
            if tipo == 1:
                matriz = cargar_secuencial()
                datos_cargados = True
                origen = "manual"
            else:
                resultado = cargar_desde_archivo()
                if resultado is not None:
                    matriz = resultado
                    datos_cargados = True
                    origen = "archivo"

        elif opcion >= 2 and opcion <= 5:
            # estas opciones requieren tener los datos cargados
            if not datos_cargados:
                print()
                print("Primero debe cargar las notas (opcion 1).")
            else:
                if opcion == 2:
                    mostrar_alumnos_menor_a(matriz, 7, "desaprobados (con alguna nota menor a 7)")
                elif opcion == 3:
                    mostrar_alumnos_menor_a(matriz, 4, "con aplazos (con alguna nota menor a 4)")
                elif opcion == 4:
                    mostrar_porcentajes(matriz)
                elif opcion == 5:
                    mostrar_mejor_trimestre(matriz)

        elif opcion == 6:
            # si los datos se cargaron a mano, se guardan en un CSV con la fecha
            if datos_cargados and origen == "manual":
                nombre = funciones.nombre_archivo_con_fecha()
                funciones.guardar_matriz_en_csv(matriz, nombre)
                print()
                print("Los datos cargados manualmente se guardaron en:", nombre)
            print("Programa finalizado.")
            salir = True


# punto de entrada del programa
if __name__ == "__main__":
    main()
