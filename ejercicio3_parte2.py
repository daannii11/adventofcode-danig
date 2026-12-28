from itertools import combinations

with open("input.txt", "r") as archivo:
    mapa = [linea.strip() for linea in archivo if linea.strip()]

arboles = set()

for fila in range(len(mapa)):
    for columna in range(len(mapa[fila])):
        if mapa[fila][columna] == "#":
            arboles.add((columna, fila))

resultado = 0

for (x1, y1), (x2, y2) in combinations(arboles, 2):

    dx = x2 - x1
    dy = y2 - y1

    for rx, ry in ((-dy, dx), (dy, -dx)):

        punto1 = (x1 + rx, y1 + ry)
        punto2 = (x2 + rx, y2 + ry)

        if punto1 in arboles and punto2 in arboles:
            resultado += 1

print("numero de cuadrados:", resultado // 4)
