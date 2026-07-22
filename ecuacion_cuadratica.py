a = float(input("ingrese numero a: "))
b = float(input("ingrese numero b: "))
c = float(input("ingrese numero c: "))

discriminante = b**2 - 4*a*c

if discriminante > 0 and a != 0:
    print("la raiz tiene solucion)")
else:
    print("la raiz no tiene solucion")
    