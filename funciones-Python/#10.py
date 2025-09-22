#10. Escribir una función que convierta un número decimal en binario y otra que convierta un número binario en decimal.

def dec_a_bin(numero):
    # bin() devuelve '0b...' → con [2:] sacamos el prefijo
    return bin(numero)[2:]


def numbin_A_dec(binario):
    # int con base 2
    return int(binario, 2)

print(dec_a_bin(25))         # '11001'
print(numbin_A_dec("11001")) # 25