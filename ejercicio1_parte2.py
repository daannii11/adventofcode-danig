
from collections import Counter

with open("input.txt", "r") as archivo:
    numeros = [int(linea.strip()) for linea in archivo if linea.strip()]

frecuencias = Counter(numeros)

menos_comunes = sorted(frecuencias.items(), key=lambda elemento: elemento[1])[:3]

resultado = 1

for numero, veces in menos_comunes:
    resultado *= numero

print("los tres numeros menos comunes son:", menos_comunes)
print("eesultado de la multiplicacion:", resultado)

