#7. Escribir una función que reciba una muestra de números en una lista y devuelva otra lista con sus cuadrados.

def cuadrados(lista):
    return [x**2 for x in lista]

muestra = [1, 2, 3, 4, 5]
print(cuadrados(muestra))  # [1, 4, 9, 16, 25]
