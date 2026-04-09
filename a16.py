def a16():
    print("=" * 40)
    print("  Algoritmo 16: Número Par o Impar")
    print("=" * 40)
    print()

    try:
        numero = int(input("Ingrese un número entero: "))

        if numero % 2 == 0:
            resultado = "PAR"
        else:
            resultado = "IMPAR"

        print()
        print(f"El número {numero} es {resultado}")

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a16()