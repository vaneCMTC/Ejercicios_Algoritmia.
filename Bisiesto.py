# Nombre: Programa para saber si el año es bisiesto o no.

#Entradas:
#   El año ingresado por el usuario para determinar si es bisiesto o no

# salidas:
#   year: Verificar si el año ingresado es bisiesto o no.

#Proceso: 
#   Se nos pide ingresar un año para Verificar si es o no bisiesto, dando como resultado un mensaje donde nos indique si el año ingresado es bisiesto o no.
year = int(input("Ingrese el año a verificar: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("El año es bisiesto.")
else:
    print("El año no es bisiesto.")