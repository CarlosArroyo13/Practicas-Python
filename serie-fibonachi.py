limite = 100
n1 = 0
n2 = 1
suma = n1+n2
while suma < limite:
    print(suma)
    n1 = n2 # Se realizan reasignaciones para tomar los valores consecutivos de la cadena 
    n2 = suma
    suma = n1+n2
