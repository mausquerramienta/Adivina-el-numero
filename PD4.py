# Proyecto del día 4
from random import randint

# Pedir datos
nombre = input("Escribe tu nombre: ")
aleatorio = randint(1, 100)
print(f"Bueno, {nombre}, he pensado un número entre 1 y 100, y tienes solo ocho intentos para adivinar, ¿cuál crees que es el número?")
contador = 1
intento = 0

# Evaluar el número
while contador <= 8:
    intento = int(input("Escoge un número: "))
    if intento not in range(1, 101):
        print("Número no válido. Escoge uno dentro del rango del 1 al 100.")
    elif intento < aleatorio:
        print("Muy pequeño.")
    elif intento > aleatorio:
        print("Muy grande.")
    else:
        print(f"¡Lo lograste!\nAdivinaste el número secreto en solo {contador} intentos.")
        break
    contador += 1

if intento != aleatorio:
    print(f"Lo siento, agotaste tus 8 intentos. El número secreto era {aleatorio}.")
