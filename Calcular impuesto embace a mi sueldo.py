salario = float(input("Ingresa tu salario mensual:"))

if salario < 10000:
    impuesto = 0
elif salario <= 30000:
    impuesto = salario * 0.10
else:
    impuesto = salario * 0.20

print(f"salario:{salario}$")
print(f"Impuesto a pagar:{impuesto}$")
print(f"salario neto:{salario - impuesto}$")