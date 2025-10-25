angulo = float(input("Ingrese el valor del angulo en grados:"))

if angulo < 90:
    print("El angulo es agudo.")
elif angulo == 90:
    print("El angulo es recto.")
elif angulo > 90 and angulo < 180:
    print("El angulo es obtuso.")
elif angulo == 180:
    print("el angulo es llano.")
else:
    print("El angulo no corresponde a un angulo agudo, recto, obtuso o llano. ")