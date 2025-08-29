# Un banco necesita evaluar créditos personales. 
# El sistema pedirá: Nombre y apellido, CUIT (validado), Ingresos mensuales, Antigüedad laboral (en años), 
# Historial crediticio: bueno / regular / malo.
print("FICHA PERSONAL: SOLICITUD DE CREDITO")
nombre_completo=input("Nombre completo: ")
CUIT=int(input("CUIT: ")) 
ingresos_mensuales=float(input("Ingresos mensuales: "))
antiguedad_laboral=int(input("Antiguedad laboral (años): "))
historia_crediticio=input("Historial crediticio: bueno || regular || malo").lower()

if len(CUIT)!=11 and CUIT[0:2] not in [20, 23, 24, 27]:
    print("CUIT INVALIDO")


#historial = malo → rechazo inmediato.
#Historial regular → hasta $1.000.000.
#Historial bueno → hasta $3.000.000.
#ingresos < $200.000 → rechazo.
#ingresos ≥ $200.000 y antigüedad < 2 años → solo puede pedir hasta $500.000.
#ingresos ≥ $200.000 y antigüedad ≥ 2 años:


if historia_crediticio not in ["bueno", "regular", "malo"]:
    print("Error en el ingreso de su historial crediticio")
else:
    if historia_crediticio == "malo":
        print("Solicitud rechazada")
    elif ingresos_mensuales < 200000:
        print("Solicitud rechazada")
    else:
        if antiguedad_laboral < 2:
            monto_aprobado = 500000
        elif antiguedad_laboral>=2:
            if historia_crediticio == "regular":
                monto_aprobado = 1000000
            elif historia_crediticio == "bueno":
                monto_aprobado = 3000000


# Ejemplo de salida
# ✔ Cliente: Pedro Sánchez
# CUIT: 20-30233444-9
# Ingresos: $280000
# Antigüedad: 3 años
# Historial: bueno
# Monto aprobado: $3,000,000
print(f"Cliente:{nombre_completo} ")
print(f"CUIT:{CUIT} ")
print(f"Ingresos: ${ingresos_mensuales}")
print(f"Antiguedad: {antiguedad_laboral} años")
print(f"Historial: {historia_crediticio}")
print(f"Monto aprobado: ${monto_aprobado}")
