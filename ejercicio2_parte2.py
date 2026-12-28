
from collections import Counter

with open("input.txt", "r") as archivo:
    programa = archivo.read().strip()

colores = "roygbv"

frecuencias = Counter(programa)

posicion = 0
distancia_total = 0

for i in range(len(programa)):
    for distancia in range(6, 0, -1):
        nueva_posicion = (posicion + distancia) % 6
        color = colores[nueva_posicion]

        if frecuencias[color] > 0:
            frecuencias[color] -= 1
            distancia_total += distancia
            posicion = nueva_posicion
            break

print("distancia maxima:", distancia_total)
