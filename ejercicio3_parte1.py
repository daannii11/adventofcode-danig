with open("input.txt", "r") as archivo:
    mapa = [linea.strip() for linea in archivo if linea.strip()]

filas = len(mapa)
columnas = len(mapa[0])

arboles = []

for fila in mapa:
    numero = 0
    for columna in range(columnas):
        if fila[columna] == "#":
            numero |= 1 << columna
    arboles.append(numero)

resultado = 0

for i in range(filas):
    for j in range(i + 1, filas):
        distancia = j - i
        comunes = arboles[i] & arboles[j]
        resultado += (comunes & (comunes >> distancia)).bit_count()

print("numero de cuadrados:", resultado)
