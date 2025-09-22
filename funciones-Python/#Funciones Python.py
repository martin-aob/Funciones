#13. función que encuentre el numero mas repetido en una lsta.

def repetidos (lista):
    conteo = {}
    for num in lista:
        if num in conteo:
            conteo[num]+= 1
        else:
            conteo[num] = 1
        
    max_rep = 0
    numero_max = None
    for num, rep in conteo.items():
        if rep > max_rep:
            max_rep = rep
            numero_max = num

    return numero_max

        
lista = [1,2,3,3,2,5]
r = repetidos(lista)
print(r)