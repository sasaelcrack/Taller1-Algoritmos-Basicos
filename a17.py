def a17():
    print("=" * 40)
    print("  Algoritmo 17: Edad de una Persona")
    print("=" * 40)
    print()

    try:
        año_nacimiento = int(input("Ingrese su año de nacimiento: "))
        año_actual     = int(input("Ingrese el año actual: "))

        if año_nacimiento > año_actual:
            print("Error: el año de nacimiento no puede ser mayor al año actual.")
        else:
            edad = año_actual - año_nacimiento
            print()
            print(f"Año de nacimiento: {año_nacimiento}")
            print(f"Año actual:        {año_actual}")
            print(f"Edad:              {edad} años")

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a17()