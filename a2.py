def a2():
    print("=" * 40)
    print("  Algoritmo 2: Área de un Rectángulo")
    print("=" * 40)
    print()

    try:
        base = float(input("Ingrese la base del rectángulo: "))
        altura = float(input("Ingrese la altura del rectángulo: "))

        area = base * altura

        print()
        print(f"El área del rectángulo es: {area}")

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a2()