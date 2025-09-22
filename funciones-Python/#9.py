#9. Escribir una función que calcule el máximo común divisor de dos números y otra que calcule el mínimo común múltiplo.

def calcular_maxcomdiv(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def calcular_mincommul(a, b):

    return abs(a * b) // calcular_maxcomdiv(a, b)


print(calcular_maxcomdiv(24, 36))   # 12
print(calcular_mincommul(24, 36))   # 72
