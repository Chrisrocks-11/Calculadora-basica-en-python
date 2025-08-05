import os

# Funciones matemáticas
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: División por cero"
    return a / b

# Bucle principal
while True:
    print("\nBienvenido a la calculadora básica")
    print("Selecciona una operación:")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    print("6. Limpiar pantalla")

    opcion = input("Ingresa el número de la operación: ")

    if opcion in ['1', '2', '3', '4']:
        try:
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
        except ValueError:
            print("⚠️ Ingresa solo números válidos.")
            continue

        if opcion == '1':
            resultado = sumar(num1, num2)
        elif opcion == '2':
            resultado = restar(num1, num2)
        elif opcion == '3':
            resultado = multiplicar(num1, num2)
        elif opcion == '4':
            resultado = dividir(num1, num2)

        print(f"El resultado es: {resultado}")

    elif opcion == '5':
        print("👋 ¡Gracias por usar la calculadora!")
        break

    elif opcion == '6':
        os.system('cls' if os.name == 'nt' else 'clear')  # Limpia la pantalla (Windows/Linux)

    else:
        print("⚠️ Opción no válida, por favor selecciona una opción válida.")

    repetir = input("¿Deseas realizar otra operación? (s/n): ").lower()
    if repetir != 's':
        print("👋 ¡Hasta luego!")
        break
