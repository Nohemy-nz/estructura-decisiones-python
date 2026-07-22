litros = float(input("ingrese litros de agua en el tanque:"))
if litros < 250:
    print("la llave del tanque debe ser abierta")
elif litros >= 450:
    print("la llave del tanque debe ser cerrada")
else:
    print("La cantidad esta dentro del rango)")
 