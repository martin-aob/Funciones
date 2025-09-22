#8. Escribir una función que reciba una muestra de números en una lista y devuelva un diccionario con su media, varianza y desviación típica.
def estadisticas(lista):
    n = len(lista)
    if n == 0:
        return {"media": None, "varianza": None, "desviacion": None}

    # media
    media = sum(lista) / n

    # varianza (promedio de los cuadrados de las diferencias con la media)
    varianza = sum((x - media) ** 2 for x in lista) / n

    # desviación típica (raíz cuadrada de la varianza)
    desviacion = varianza ** 0.5

    return {
        "media": media,
        "varianza": varianza,
        "desviacion": desviacion
    }

muestra = [2, 4, 4, 4, 5, 5, 7, 9]
print(estadisticas(muestra))
