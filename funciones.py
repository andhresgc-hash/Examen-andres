
def agregar_evaluacion():
    print("Registrando nueva evaluación")
    nombre = input("Digite el nombre del estudiante: ")
    instructor = input("Digite el nombre del instructor: ")
    fecha = input("Digite la fecha: ")
    evaluacion = input("Digite la nota de la evaluacion : ")
    print("Evaluación registrada exitosamente")
    

def consultar_evaluaciones():
    nombre = input("Digite el nombre del estudiante: ")
    fecha = input("Digite la fecha: ")
    nota = input("Digite el nota de la evaluacion: ")  

def calcular_promedio():
    nombre = input("Digite el nombre del estudiante: ")
    fecha = input("Digite la fecha: ")
    nota = input("Digite el nota de la evaluacion: ")  
    if nota <=100 or nota > 0:
        promedio = float(input("Digite las notas de las evaluaciones: "))
        if promedio <=100 or promedio > 0:
            print("El promedio de notas es:", (promedio / 3))
        else:
            print("El promedio de notas debe ser mayor a 0 y menor a 100")
    else:
        print("El nota debe ser mayor a 0 y menor a 100")
        

