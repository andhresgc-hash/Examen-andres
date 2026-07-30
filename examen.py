from persistencia import guardar_datos, cargar_datos
from funciones import agregar_evaluacion
from funciones import consultar_evaluaciones
from funciones import calcular_promedio

while True:
    print("\n--- Bienvenido a DriveSafe ---")
    print("1. Registro de evaluaciones")
    print("2. Consultar evaluación de estudiantes")
    print("3. Calcular promedio de notas")
    print("4. Salir")
    opcion = input("Digite la opción deseada: ").strip()
    if opcion == "1":
        agregar_evaluacion()
    elif opcion == "2":
        consultar_evaluaciones()
    elif opcion == "3":
        calcular_promedio()
    elif opcion == "4":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Intente nuevamente.")