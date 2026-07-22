valor_min = int(input("ingrese el valor minimo del intervalo: "))
valor_max = int(input("ingrese el valor maximo del intervalo: "))

x = int(input("ingrese un numero: "))

if x >= valor_min and x <= valor_max:
    print("El numero", x, "se encuentra dentro del intervalo")
else:
    print("El numero", x, "no se encuentra dentro del intervalo")