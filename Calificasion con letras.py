calificacion = float(input("Ingresa tu calificación (0-100):"))


if calificacion < 0 or calificacion > 100:
    print("Calificación no válida. Debe estar entre 0 y 100. >:(")
elif calificacion >= 90:
    print("Felicidades, Tu calificación en letra es: A :)")
elif calificacion >= 80:
    print("Felicidades, Tu calificación en letra es: B :)")
elif calificacion >= 70:
    print("Mas esfuerso para la proxima, Tu calificación en letra es: C :/")
elif calificacion >= 60:
    print("Lo siento, Tu calificación en letra es: D :(")
else:
    print("Para eso mejor nada wey, Tu calificación en letra es: F >:(")
