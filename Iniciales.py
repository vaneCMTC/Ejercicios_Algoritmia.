# Nombre: Programa para obtener iniciales en may´´usculas

#Entradas:
#   Variable: Función,
#   Variable: Función

# salida:
#    iniciales: La primera letra de Nombre y Apellidol

#Poceso: Pide el nombre y el  apellido de la persona, extrae la primera letra del nobre y el apellido de la persona.Imprime en mayúcula las iniciales



# Pedir nombre y apellido
nombre = input("Ingresa tu nombre: ")
apellido = input("ingresa tu apellido: ")

# Tomar la primera letra de cada uno y ponerla en mayúsccula
iniciales = nombre[0].upper() + apellido[0].upper()

#Mostrar el resultado
print("Tus iniciale son: ", iniciales)