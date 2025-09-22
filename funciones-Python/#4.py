#4. Escribir una función que calcule el total de una factura tras aplicarle el IVA. 
# La función debe recibir la cantidad sin IVA y el porcentaje de IVA a aplicar, 
# y devolver el total de la factura. Si se invoca la función sin pasarle el porcentaje de IVA, deberá aplicar un 21%.

def total_factura(cantidad, iva=21):
    """
    cantidad: precio sin IVA
    iva: porcentaje de IVA (por defecto 21%)
    """
    return cantidad * (1 + iva / 100)


print(total_factura(100))      # 121.0 (usa 21%)
print(total_factura(100, 10))  # 110.0 (usa 10%)
