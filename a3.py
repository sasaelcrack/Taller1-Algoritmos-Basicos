def a3():
    print("=" * 40)
    print("  Algoritmo 3: Conversión de Temperatura")
    print("=" * 40)
    print()

    try:
        celsius = float(input("Ingrese la temperatura en grados Celsius: "))

        fahrenheit = (celsius * 9/5) + 32

        print()
        print(f"{celsius}°C equivale a {fahrenheit}°F")

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a3()