n1 = float(input("Ingrese la primera nota: "))
n2 = float(input("Ingrese la segunda nota: "))
n3 = float(input("Ingrese la tercera nota: "))
n4 = float(input("Ingrese la cuarta nota: "))
n5 = float(input("Ingrese la quinta nota: "))

definitiva = (n1 + n2 + n3 + n4 + n5) / 5
print("La nota definitiva es:", definitiva)

if definitiva > 3.5:
    print("El estudiante gano el curso")
else:
    print("El estudiante perdio el curso")