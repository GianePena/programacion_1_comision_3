# Un hospital quiere organizar turnos según el tipo de paciente. 
# El sistema debe pedir: Nombre completo.
# 	•	DNI (validado).
# 	•	Edad.
# 	•	Obra social (sí/no).
# 	•	Prioridad médica: (1 = emergencia, 2 = urgente, 3 = control).

print("SOLICITUD DE TURNO: DATOS DEL PACIENTE:")
nombre_completo=input("Nombre completo: ")
DNI=input("DNI: ")
edad=int(input("Edad: "))
obra_social=input("Obra social: SI || NO ").lower()
priodad_medica=int(input("Nivel de urgencia: ingrese el numero correspondiente:  1)Emergencia || 2)Urgente || 3)Control: "))


prioridad={
    1:"emergencia",
    2:"urgente",
    3:"control"
}
if DNI=="" and len(DNI)<7 and len(DNI)>9:
    print("Erro al ingresar dni: DNI INVALIDO")
else:
    pass

# prioridad = 1 → asignar inmediatamente a guardia (fin del programa).
# prioridad = 2 →
# Si tiene obra social → turno en menos de 24 hs.
# Si no tiene obra social → turno en 48 hs.
# Si prioridad = 3 →
# Si edad > 65 → turno preferencial en 72 hs.
# Caso contrario → turno normal en 7 días.

if prioridad[priodad_medica]=="emergencia": 
    turno="Asignacion de guardia"
elif prioridad[priodad_medica]=="urgente":
    if obra_social=="si":
        turno="Turno en menos de 24hs"
    else:
        turno="Turno en 48hs"
elif prioridad[priodad_medica]=="control":
    if edad>65:
        turno="Preferecinal en 72hs"
    else:
        print("Turno normal en 7 dias")

# Ejemplo de salida
# ✔ Paciente: María Gómez
# DNI: 30123456
# Edad: 70
# Prioridad: 3
# Turno asignado: Preferencial en 72 hs

print(f"Paciente: {nombre_completo}")
print(f"DNI: {DNI}")
print(f"Edad: {edad}")
print(f"Prioridad: {priodad_medica} || {prioridad[priodad_medica]}")
print(f"Turno asignado: {turno}")

