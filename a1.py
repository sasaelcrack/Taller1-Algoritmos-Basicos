def a1():
    print("=" * 40)
    print("  Algoritmo 1: Suma y Promedio")
    print("=" * 40)
    print()

    try:
        x = int(input("Ingrese el primer número entero: "))
        y = int(input("Ingrese el segundo número entero: "))
        z = int(input("Ingrese el tercer número entero: "))

        suma = x + y + z
        promedio = suma / 3

        print()
        print("La suma total es:", suma)
        print("El promedio es:", promedio)

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a1()