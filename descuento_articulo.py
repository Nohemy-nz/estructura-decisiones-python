precio = float(input("Ingrese el precio del artículo: "))

if precio >= 150.000:
    descuento = precio * 0.5
else:
    descuento = 0

print("El descuento del artículo es de:", descuento)