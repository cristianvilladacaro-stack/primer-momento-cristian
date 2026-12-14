from colorama import Fore, Style, init
def mostrar_menu():
    print("\n===== REGISTRO ACADEMICO =====")
    print("1. Registrar estudiante")
    print("2. Registrar nota")
    print("3. Ver promedio")
    print("4. Ver reporte general")
    print("5. Salir")


def registrar_estudiante(estudiantes):
    nombre = input("Nombre del estudiante: ").lower().strip()

    if nombre == "":
        print("El nombre no puede estar vacio")
    elif nombre in estudiantes:
        print("El estudiante ya esta registrado")
    else:
        estudiantes[nombre] = []
        print(Fore.GREEN + "Estudiante registrado correctamente")


def registrar_nota(estudiantes):
    nombre = input("Nombre del estudiante: ").lower().strip()

    if nombre not in estudiantes:
        print(Fore.RED + "El estudiante no esta registrado")
        return

    nota = float(input("Ingrese la nota (0.0 a 5.0): "))

    while nota < 0 or nota > 5:
        print("La nota debe estar entre 0.0 y 5.0")
        nota = float(input("Ingrese la nota nuevamente: "))

    estudiantes[nombre].append(nota)
    print("Nota registrada correctamente")


def calcular_promedio(notas):
    if len(notas) == 0:
        return None

    suma = 0
    for nota in notas:
        suma = suma + nota

    return suma / len(notas)


def ver_promedio(estudiantes):
    nombre = input("Nombre del estudiante: ").lower().strip()

    if nombre not in estudiantes:
        print("El estudiante no esta registrado")
    elif len(estudiantes[nombre]) == 0:
        print("El estudiante aun no tiene notas")
    else:
        promedio = calcular_promedio(estudiantes[nombre])
        print("Promedio de", nombre, ":", round(promedio, 2))


def ver_reporte(estudiantes):
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados")
        return

    print("\n===== REPORTE GENERAL =====")
    for nombre in estudiantes:
        if len(estudiantes[nombre]) == 0:
            print(nombre, "- Sin notas registradas")
        else:
            promedio = calcular_promedio(estudiantes[nombre])
            print(nombre, "- Promedio:", round(promedio, 2))


def ejecutar_aplicacion():
    estudiantes = {}

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            registrar_estudiante(estudiantes)
        elif opcion == "2":
            registrar_nota(estudiantes)
        elif opcion == "3":
            ver_promedio(estudiantes)
        elif opcion == "4":
            ver_reporte(estudiantes)
        elif opcion == "5":
            print("Aplicacion finalizada")
            break
        else:
            print("Opcion no valida. Intente nuevamente")


ejecutar_aplicacion()
