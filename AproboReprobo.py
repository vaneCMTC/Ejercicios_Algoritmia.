# Nombre: Programa para saber si el alumno aprobó o reprobó el examen
#Entradas:
#   Ingresar la nota del alumno para saber si aprobó o reprobó.

# salidas:
#   Determinar si la nota ingresada es mayor o menor a 60.

#Proceso: 
#   Se nos solicita ingresar la nota para verificar si aprobó

nota = float(input("Ingresa la nota del alumno: "))

if nota >= 60:
    print("El alumno aprobó el examen.")
else:
    print("El alumno reprobó el examen.")