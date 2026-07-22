# Programa: Descuento de artículos

print("1. Textil")
print("2. Electrodoméstico")
print("3. Elementos de cocina")
print("4. Videojuegos")

tipo = int(input("Seleccione el tipo de artículo: "))

precio = float(input("Ingrese el precio del artículo: "))

if tipo == 1:
    descuento = precio * 0
elif tipo == 2:
    descuento = precio * 0.037
elif tipo == 3:
        descuento = precio * 0.042
elif tipo == 4:
    descuento = precio * 0.078

print("El descuento es:", descuento)