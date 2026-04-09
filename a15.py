def a15():
    print("=" * 40)
    print("  Algoritmo 15: Mayor de Dos Números")
    print("=" * 40)
    print()

    try:
        numero1 = int(input("Ingrese el primer número: "))
        numero2 = int(input("Ingrese el segundo número: "))

        print()
        if numero1 > numero2:
            print(f"El número mayor es: {numero1}")
        elif numero2 > numero1:
            print(f"El número mayor es: {numero2}")
        else:
            print(f"Los números son iguales: {numero1}")

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a15()