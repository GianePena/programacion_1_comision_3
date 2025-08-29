# El programa debe calcular el impuesto anual que debe pagar una persona en función de sus ingresos y edad:
# Pedir: Nombre completo, Edad, Ingresos anuales

print("CALCULO DE IMPUESTO ANUAL")
nombre_completo=input("Nombre completo: ")
edad=int(input("Edad: "))
ingresos_anuales=float(input("Ingresos anuales: $"))



#ingresos < $500.000 → No paga impuestos.
#ingresos ≥ $500.000 y < $2.000.000 → paga 10%.
#ingresos ≥ $2.000.000 y < $5.000.000 → paga 20%.
# ingresos ≥ $5.000.000 → paga 35%.
# Si la persona tiene más de 65 años, el impuesto se reduce en un 50%.
# Salida clara con nombre, ingresos, edad e impuesto final.
if ingresos_anuales>0:
    if ingresos_anuales<500000:
        porcentaje_de_impuestos=0
    elif ingresos_anuales<2000000:
        porcentaje_de_impuestos=0.10
    elif ingresos_anuales<5000000:
        porcentaje_de_impuestos=0.20
    elif ingresos_anuales>=5000000:
        porcentaje_de_impuestos=0.35
else:
    print("Error al ingresar ingresos anuales")

if edad>=0 : 
    if edad>65:
        porcentaje_de_impuestos=porcentaje_de_impuestos/2
else:
    print("Error al ingresar edad")

print(f"Nombre: {nombre_completo}")
print(f"Edad: {edad}")
print(f"Ingresos anuales: ${ingresos_anuales}")
print(f"Impuestos: ${ingresos_anuales*porcentaje_de_impuestos}")