import random


def jugar():
    print("¡Bienvenido al juego de adivinanza de números!")

    # Definir el rango del número secreto
    min_num = 1
    max_num = 100

    # Elegir un número aleatorio entre min_num y max_num
    numero_secreto = random.randint(min_num, max_num)

    # Inicializar el número de intentos
    intentos = 0

    while True:
        # Pedir al jugador que ingrese un número
        try:
            adivinanza = int(
                input(f"Adivina un número entre {min_num} y {max_num}: "))
        except ValueError:
            print("Por favor, ingresa un número válido.")
            continue

        intentos += 1

        # Verificar si la adivinanza es correcta
        if adivinanza < numero_secreto:
            print("El número es mayor. Inténtalo de nuevo.")
        elif adivinanza > numero_secreto:
            print("El número es menor. Inténtalo de nuevo.")
        else:
            print(f"¡Felicidades! Has adivinado el número en {
                  intentos} intentos.")
            break


# Ejecutar el juego
jugar()