#3. Escribir una función que reciba un número entero positivo y devuelva su factorial.

def factorial(n):
    if n < 0:
        return None  # Factorial no definido para negativos
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado

print(factorial(5))  # 120
