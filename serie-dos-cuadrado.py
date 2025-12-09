import pprint
for i in range(1, 101):
    cuadrado = i**2
    print(f"El cuadrado de {i} es {cuadrado}")

lista = []
for i in range(1, 101):
    Cubo = i**3
    lista.append(Cubo)
pprint.pprint(lista, width=1)
