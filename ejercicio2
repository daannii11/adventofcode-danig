

with open("input.txt", "r") as archivo:
    programa = archivo.read().strip()

colores = "roygbv"

posicion = 0

distancia_total = 0

for color in programa:

    nueva_posicion = colores.index(color)

    distancia = (nueva_posicion - posicion) % 6

    if distancia == 0:
        distancia = 6

    distancia_total += distancia
    posicion = nueva_posicion

print("Distancia total recorrida:", distancia_total)
