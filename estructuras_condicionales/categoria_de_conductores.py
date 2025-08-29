# Un sistema de tránsito clasifica conductores en base a su edad y experiencia.
# Pedir: nombre, edad, y años de experiencia conduciendo.

print("FORMULARIO CLASIFICAION DE CONDUCTORES")
nombre_del_conductor=input("Conductor: ")
edad_del_conductor=int(input("Edad del conductor: "))

# Si edad < 18 → No puede conducir.
# Si edad ≥ 18 y experiencia < 1 → Principiante.
# Si edad ≥ 21 y experiencia entre 1 y 5 años → Conductor intermedio.
# Si edad ≥ 30 y experiencia > 10 → Conductor profesional.
# En cualquier otro caso → Conductor estándar.

if edad_del_conductor<18:
    print("Menor de edad: No puede conducir")
else: 
    años_de_experiencia=float(input("Años de experiencia condiciendo: "))
    if años_de_experiencia<1:
        print("Categoria de conduccion: Principiante")
    elif edad_del_conductor>=21 and (años_de_experiencia>=1 and años_de_experiencia<5):
        print("Categoria de conduccion: Conductor intermedio")
    elif edad_del_conductor>=30 and años_de_experiencia>10:
        print("Categoria de conduccion: Conductor profesional")
    else:
        print("Categoria: Conductor estandar")