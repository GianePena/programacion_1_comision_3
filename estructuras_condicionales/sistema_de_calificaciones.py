# Se desea determinar el estado académico de un alumno en base a 3 notas parciales.
# Pedir: nombre, legajo, y las 3 notas (enteros entre 0 y 10).
# Cálculo: promedio.
from colorama import init, Fore, Style

alumno=input("Nombre del alumno: ").title()
legajo=int(input("Numero de legajo: "))
notas=input("Ingrese las notas sepradas por coma: ")
nota_lista=notas.split(",")
promedio=(int(nota_lista[0]) + int(nota_lista[1]) + int(nota_lista[2]))/3



# Si alguna nota < 4 → Desaprobado directo.
# Si promedio < 6 → Desaprobado.
# Si promedio entre 6 y 7 → Aprobado con final.
# Si promedio ≥ 8 → Promocionado.
# Mostrar resultados con colores y estado académico final.
if int(nota_lista[0]) < 4 or int(nota_lista[1]) < 4 or int(nota_lista[2]) < 4:
    print(Fore.RED +"Desaprobado directo")
elif promedio<6:
    print(Fore.RED +"Desaprobado")
elif  promedio<8:
    print(Fore.YELLOW+"Aprobado con final")
elif promedio>=8 and promedio<=10:
    print(Fore.GREEN+"Promocionado")
else:
    print(Fore.RED +"Error numero de nota invalido")


print(Fore.WHITE+f"Alumno: {alumno}, legajo nº: {legajo}, promedio: {promedio:.2f}")