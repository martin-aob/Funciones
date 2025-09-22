#5. Escribir una función que calcule el área de un círculo y otra que calcule el volumen de un cilindro usando la primera función.

import math

def area_circulo(radio):
    return math.pi * radio ** 2

def volumen_cilindro(radio, altura):
    return area_circulo(radio) * altura


print(area_circulo(3))        # 28.27...
print(volumen_cilindro(3, 5)) # 141.37...

