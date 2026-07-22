min1 = int(input("Ingrese el valor mínimo del intervalo 1: "))
max1 = int(input("Ingrese el valor máximo del intervalo 1: "))

min2 = int(input("Ingrese el valor mínimo del intervalo 2: "))
max2 = int(input("Ingrese el valor máximo del intervalo 2: "))

min3 = int(input("Ingrese el valor mínimo del intervalo 3: "))
max3 = int(input("Ingrese el valor máximo del intervalo 3: "))

x = int(input("Ingrese un número: "))

if (x > min1 and x < max1) or (x > min2 and x < max2) or (x > min3 and x < max3):
    print("el numero esta dentro de alguno de los intervalos")
else:
    print("el numero no pertenece a ninguno de los intervalos")