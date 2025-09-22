#6. Escribir una función que reciba una muestra de números en una lista y devuelva su media.

def media(lista):
    if len(lista) == 0:
        return None
    return sum(lista) / len(lista)


print(media([2, 4, 6, 8]))  # 5.0
