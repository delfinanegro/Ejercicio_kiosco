precio = 50
cantidad = 4
# ERROR: el total no es precio + cantidad, sino precio * cantidad
total = precio + cantidad 
# ERROR: el impuesto no es * 10, eso lo multiplica por 10
# para sacar el 10% hay que usar total * 0.10 o (total * 10) / 100
impuesto = total * 10 
total_final = total + impuesto
print(total_final)
