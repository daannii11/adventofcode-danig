
from collections import Counter


with open("input.txt", "r") as archivo:
    numeros = [int(linea.strip()) for linea in archivo if linea.strip()]


frecuencias = Counter(numeros)


mas_comunes = frecuencias.most_common(3)


resultado = 1

for numero, veces in mas_comunes:
    resultado = resultado * numero

print("Los tres números más comunes son:", mas_comunes)
print("Resultado de la multiplicación:", resultado)
