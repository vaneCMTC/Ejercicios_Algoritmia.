numero1 = int(input("Ingresa el primer número: "))
numero2 = int(input("Ingresa el segundo número: "))

if numero2 == 0:
    print("No se puede dividir entre cero.")
elif numero1 % numero2 == 0:
    print(f"{numero1} es múltiplo de {numero2}.")