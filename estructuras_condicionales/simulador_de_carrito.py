# El sistema simula una compra en línea.
# Nombre del cliente
# Cantidad de productos (validar entero positivo)
# Monto total de la compra (float positivo)
# Medio de pago (efectivo, debito, credito, mercado_pago)

print("COMPLETE SUS DATOS PARA REALIZAR LA COMPRA")
cliente = input("Nombre completo: ")

cantidad = int(input("Cantidad de productos: "))
if cantidad <= 0:
    print("Error: cantidad de productos inválida")

precio_producto = 1200.5
total = precio_producto * cantidad
medio = input("Medio de pago: efectivo | credito | debito | mp: ").lower()


descuento_pago = 0
recargo_pago = 0
descuento_cantidad = 0


#efectivo → 15% de descuento.
#debito → 10% de descuento.
#credito → recargo de 5%.
# mercado_pago → 20% de descuento, pero solo si el total > $10.000.
# Si el cliente compra más de 10 productos, agregar un descuento extra del 5% sobre el total final.

if medio == "efectivo":
    descuento_pago = total * 0.15
elif medio == "debito":
    descuento_pago = total * 0.10
elif medio == "credito":
    recargo_pago = total * 0.05
elif medio == "mp":
    if total > 10000:
        descuento_pago = total * 0.20
else:
    print("Medio de pago incorrecto")

total_final = total - descuento_pago + recargo_pago

if cantidad > 10:
    total_final=total_final*0.05


print(f"Titular de la compra: {cliente}")
print(f"Cantidad de productos: {cantidad} * ${precio_producto:.2f} = ${total:.2f}")
if descuento_pago>0:
    print(f"Descuento: ${descuento_pago:.2f}")
elif recargo_pago > 0:
    print(f"Recargo: ${recargo_pago:.2f}")
if descuento_cantidad > 0:
    print(f"Descuento por cantidad de productos: ${descuento_cantidad:.2f}")
print(f"Total a pagar: ${total_final:.2f}")