def a18():
    print("=" * 40)
    print("  Algoritmo 18: Clasificación por Edad")
    print("=" * 40)
    print()

    try:
        edad = int(input("Ingrese su edad: "))

        if edad < 0:
            print("Error: la edad no puede ser negativa.")
        elif edad < 18:
            clasificacion = "MENOR DE EDAD"
        elif edad < 60:
            clasificacion = "ADULTO"
        else:
            clasificacion = "ADULTO MAYOR"

        if edad >= 0:
            print()
            print(f"Edad:           {edad} años")
            print(f"Clasificación:  {clasificacion}")

    except ValueError:
        print("Error: debes ingresar un número válido.")

if __name__ == "__main__":
    a18()