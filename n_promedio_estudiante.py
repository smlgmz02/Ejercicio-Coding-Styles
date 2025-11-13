print("*BIENVENIDO AL PORTAL DE NOTAS*")
print("Usted aprobará si su promedio es mayor o igual a 70")

nota1 = float(input("Por favor, Ingrese la nota 1: "))
nota2 = float(input("Por favor, Ingrese la nota 2: "))
nota3 = float(input("Por favor, Ingrese la nota 3: "))

promedio = (nota1 + nota2 + nota3) / 3

if promedio >= 70:
    print(f"¡Felicidades! Su promedio es de: {promedio:.2f}. Usted ha aprobado.")
else:
    print(f"Lo siento, usted no ha aprobado. Su promedio es de: {promedio:.2f}.")
