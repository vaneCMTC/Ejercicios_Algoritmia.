salario = float(input("Ingresa tu salario: "))

if salario <= 1000:
    impuesto = 0
elif salario <= 3000:
    impuesto = salario * 0.10
else:
    impuesto = salario * 0.20

print(f"El impuesto a pagar es: ${impuesto:.2f}")