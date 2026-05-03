# Definición inicial de variables
numero1 = 0.0
numero2 = 0.0
resultado = 0.0
suma = 0.0
resta = 0.0
multiplicacion = 0.0
division = 0.0

# Bucle principal
while True:
    # Entrada de datos
    try:
        numero1 = float(input("Ingrese el primer numero: "))
        numero2 = float(input("Ingrese el segundo numero: "))
    except ValueError:
        print("Error: Favor ingresar valores numericos validos.\n")
        continue

    # Operaciones matematicas
    suma = numero1 + numero2
    resta = numero1 - numero2
    multiplicacion = numero1 * numero2

# Verificacion para evitar division entre cero
    if numero2 != 0:
        division = numero1 / numero2
    else:
        division = "Error: No se puede dividir entre cero"

    # Mostrar resultados
    print("\n--- Resultados ---")
    print("Suma:", suma)
    print("Resta:", resta)
    print("Multiplicacion:", multiplicacion)
    print("Division:", division)

    # Estructura de control de flujo: comparacion numerica
    print("\n--- Comparacion ---")
    if numero1 > numero2:
        print("El primer numero es mayor que el segundo.")
    elif numero1 < numero2:
        print("El segundo numero es mayor que el primero.")
    else:
        print("Ambos numeros son iguales.")

    # Confirmar si el usuario desea repetir el proceso
    continuar = input("\nDesea realizar otra operacion? (si/no): ")
    if continuar != "si":
        print("Gracias por usar el programa.")
        break

    print("\n" + "-"*40 + "\n")
