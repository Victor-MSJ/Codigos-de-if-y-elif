num1 = int(input("Ingrese el primer numero:"))
num2 = int(input("Ingrese el segundo numero:"))
num3 = int(input("Ingrese el terser numero:"))

if num1 > num2 and num1 > num3:
    print("El primer numero es mayor")
elif num2 > num1 and num2 > num3:
    print("El segundo numero es mayor")
else:
    print("El terser numero es mayor")