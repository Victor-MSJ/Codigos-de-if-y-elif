num1 = float(input("Ingrese el primer numero:"))
num2 = float(input("Ingrese el segundo numero:"))
num3 = float(input("Ingresa el terser numero:"))

if num1 > 0 and num2 > 0 and num3 > 0:
    print("Todos los numeros son positivos.")
elif num1 < 0 and num2 < 0 and num3 < 0:
    print("Todos los numeros son negativos.")
elif num1 == 0 and num2 == 0 and num3 == 0:
    print("Hay al menos un cero.")
else:
    print("Los numeros son mixtos.")