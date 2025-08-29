# El sistema debe administrar retiros de dinero de un cajero.
# 	•	Pedir:
# 	•	Nombre del usuario
# 	•	PIN (validación con 3 intentos máximos)
# 	•	Saldo inicial (definido en el sistema, por ejemplo $50.000).
# 	•	Luego, permitir retiro de dinero bajo condiciones:
# 	•	El monto debe ser múltiplo de 1000.
# 	•	No puede superar el saldo disponible.
# 	•	Si el retiro supera los $20.000 → cobrar una comisión del 2%.
# 	•	El usuario puede cancelar en cualquier momento escribiendo "cancelar".
# 	•	Mostrar saldo actualizado.

username = input("Username: ")
PIN = 539
saldo = 50000.00

# Primer intento de PIN
pin_ingresado = int(input("Ingrese su PIN: "))
if pin_ingresado != PIN:
    print("PIN INCORRECTO: INGRESE NUEVAMENTE")
    pin_ingresado = int(input("Segundo intento de PIN: "))
    if pin_ingresado != PIN:
        print("PIN INCORRECTO: INGRESE NUEVAMENTE")
        pin_ingresado = int(input("Tercer intento de PIN: "))
        if pin_ingresado != PIN:
            print("Número de intentos máximos alcanzado, pruebe más tarde")
        else:
            pass
else:
    pass


if pin_ingresado == PIN:
    print(f"Bienvenido {username}")
    print(f"Saldo inicial: ${saldo:.2f}")
    
    retiro = input("Desea retirar dinero: SI | NO: ").lower()
    
    if retiro == "si":
        monto_a_retirar = input("Monto que desea retirar: ")
        
        if monto_a_retirar.lower() == "cancelar":
            print("Operación cancelada")
        elif monto_a_retirar.replace(".", "", 1).isdigit():
            monto_a_retirar = float(monto_a_retirar)
            
            if monto_a_retirar > saldo:
                print("Monto insuficiente")
            elif monto_a_retirar % 1000 != 0:
                print("Error: El monto debe ser múltiplo de $1000")
            else:
                confirmacion = input("Desea continuar con la operación? si | cancelar: ").lower()
                if confirmacion == "cancelar":
                    print("Operación cancelada")
                else:
                    if monto_a_retirar > 20000:
                        comision = monto_a_retirar * 0.02
                        saldo -= (monto_a_retirar + comision)
                        print(f"Operación exitosa. Se aplicó comisión de ${comision:.2f}. Saldo restante: ${saldo:.2f}")
                    else:
                        saldo -= monto_a_retirar
                        print(f"Operación exitosa. Saldo restante: ${saldo:.2f}")
        else:
            print("Monto no válido")
    else:
        print("Operación cancelada")