# Nombre y apellido.
# Edad (validada).
# Promedio general (0–10, validado).
# Ingresos familiares mensuales (validado).

nombre_completo=input("Ingrese nombre completo: ")
edad=int(input("Ingrese edad: "))
promedio_general=int(input("Promedio general: "))
ingresos_familiares_mensuales=float(input("Ingresos familiares mensuales: "))
promedio=[0,1,2,3,4,5,6,7,8,9,10]


if edad==0 and (edad<15 and edad>100):
    print("Edad invalida") 
else: 
    pass


# Si el promedio es menor a 6 → automáticamente rechazado.
# Si el promedio es 6 o más:
# Si los ingresos familiares < $300.000 → beca completa.
# Si los ingresos entre $300.000 y $600.000 → media beca.
# Si los ingresos > $600.000 → rechazado.

if ((promedio_general in promedio) and (promedio_general>6)) and (ingresos_familiares_mensuales <=0):
    beca="sin"
    if ingresos_familiares_mensuales<10000 and ingresos_familiares_mensuales>1000000:
        print("Ingresos mensuales invalidos")
    else:
        if ingresos_familiares_mensuales<300000:
            beca="beca completa"
        elif ingresos_familiares_mensuales>=300000 and ingresos_familiares_mensuales<600000:
            beca="media beca"
        else:
            beca="rechazada"
else: 
    print("Rechazado")

print("RESULTADO: ")
print(f"{nombre_completo}, {edad} años")
print(f"Promedio: {promedio_general}")
print(f"Ingresos: {ingresos_familiares_mensuales}")
print(f"Solicitud de beca: {beca}")
