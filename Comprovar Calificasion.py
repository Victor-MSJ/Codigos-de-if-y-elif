calificasion = float(input("Ingrse su calificasion (0-100):"))

if calificasion < 0 or calificasion > 100:
    print("Calificasion no valida deve estar entre 0 y 100.")

elif calificasion >= 60:
    print(" Felizidades, Aprobaste. :) ")
else:
    print("Que mal, Reprobaste. :( " )