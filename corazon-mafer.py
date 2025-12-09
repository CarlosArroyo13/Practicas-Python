for y in range(15, -15, -1):
    linea = ""
    for x in range(-30, 30):
        ecuacion = ((x*0.05)**2 + (y*0.1)**2 - 1)**3 - (x*0.05)**2*(y*0.1)**3
        if ecuacion <= 0:
            linea += "México"[(x - y) % 6]
        else:
            linea += " "
    print(linea)